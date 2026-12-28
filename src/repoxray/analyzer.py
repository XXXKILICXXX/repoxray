"""Dependency graph builder, token heatmap aggregator, reading order & compressed LLM map."""

from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from typing import Any

from .parsers import parse_file
from .scanner import ScannedFile, estimate_tokens, scan_repository


def _build_module_index(files: list[ScannedFile]) -> dict[str, str]:
    """Map probable module/import identifiers to relative POSIX paths."""
    idx: dict[str, str] = {}
    for f in files:
        p = PurePosixPath(f.rel_path)
        no_ext = p.with_suffix("").as_posix()
        idx[no_ext] = f.rel_path
        idx[f.rel_path] = f.rel_path

        parts = list(p.with_suffix("").parts)
        if parts and parts[-1] in ("__init__", "index"):
            pkg = "/".join(parts[:-1])
            if pkg:
                idx[pkg] = f.rel_path

        # Python dotted paths (including stripping leading src/)
        py_parts = parts[1:] if parts and parts[0] == "src" else parts
        if py_parts:
            idx[".".join(py_parts)] = f.rel_path
            if py_parts[-1] == "__init__" and len(py_parts) > 1:
                idx[".".join(py_parts[:-1])] = f.rel_path
            idx[py_parts[-1]] = idx.get(py_parts[-1], f.rel_path)

    return idx


def _resolve_import(src_path: str, imp: str, mod_index: dict[str, str]) -> str | None:
    imp = imp.strip()
    if not imp:
        return None

    src_dir = PurePosixPath(src_path).parent

    # Relative JS/TS imports: ./foo or ../bar
    if imp.startswith("./") or imp.startswith("../"):
        joined = PurePosixPath(src_dir, imp)
        parts: list[str] = []
        for part in joined.parts:
            if part == "..":
                if parts:
                    parts.pop()
            elif part != ".":
                parts.append(part)
        norm = "/".join(parts)
        if norm in mod_index:
            return mod_index[norm]
        return None

    # Relative Python imports: .foo or ..bar
    if imp.startswith("."):
        dots = len(imp) - len(imp.lstrip("."))
        tail = imp[dots:].replace(".", "/")
        base_parts = list(src_dir.parts)
        up = dots - 1
        if up > 0:
            base_parts = base_parts[:-up] if up < len(base_parts) else []
        candidate = "/".join([*base_parts, tail]) if tail else "/".join(base_parts)
        if candidate in mod_index:
            return mod_index[candidate]
        dotted = candidate.replace("/", ".")
        if dotted in mod_index:
            return mod_index[dotted]
        return None

    # Direct match or dotted match
    if imp in mod_index:
        return mod_index[imp]
    slash = imp.replace(".", "/")
    if slash in mod_index:
        return mod_index[slash]
    tail_name = imp.split(".")[-1].split("/")[-1].split("::")[-1]
    if tail_name in mod_index and mod_index[tail_name] != src_path:
        # Only use basename fallback when import looks project-local (multi-segment)
        if "." in imp or "/" in imp or "::" in imp:
            return mod_index[tail_name]
    return None


def analyze_repository(root: Path, repo_name: str | None = None, max_files: int = 800) -> dict[str, Any]:
    """Run full X-Ray analysis: nodes, edges, token heatmap, reading order, and LLM map."""
    root = root.resolve()
    name = repo_name or root.name
    scanned = scan_repository(root, max_files=max_files)
    mod_index = _build_module_index(scanned)

    nodes: list[dict[str, Any]] = []
    edges_set: set[tuple[str, str]] = set()
    in_degree: Counter[str] = Counter()
    out_degree: Counter[str] = Counter()
    lang_tokens: Counter[str] = Counter()
    lang_files: Counter[str] = Counter()
    folder_tokens: Counter[str] = Counter()
    folder_files: Counter[str] = Counter()

    parsed_map = {}
    for f in scanned:
        parsed = parse_file(f.language, f.content, f.rel_path)
        parsed_map[f.rel_path] = parsed
        lang_tokens[f.language] += f.tokens
        lang_files[f.language] += 1
        top_folder = PurePosixPath(f.rel_path).parts[0] if "/" in f.rel_path else "(root)"
        folder_tokens[top_folder] += f.tokens
        folder_files[top_folder] += 1

        for imp in parsed.imports:
            target = _resolve_import(f.rel_path, imp, mod_index)
            if target and target != f.rel_path:
                edges_set.add((f.rel_path, target))

    for src, dst in edges_set:
        out_degree[src] += 1
        in_degree[dst] += 1

    total_tokens = sum(f.tokens for f in scanned)
    total_lines = sum(f.lines for f in scanned)

    for f in scanned:
        p = parsed_map[f.rel_path]
        top_folder = PurePosixPath(f.rel_path).parts[0] if "/" in f.rel_path else "(root)"
        token_share = round((f.tokens / total_tokens * 100.0), 2) if total_tokens else 0.0
        nodes.append(
            {
                "id": f.rel_path,
                "label": PurePosixPath(f.rel_path).name,
                "folder": top_folder,
                "language": f.language,
                "lines": f.lines,
                "tokens": f.tokens,
                "token_share": token_share,
                "classes": p.classes,
                "functions": p.functions,
                "imports": p.imports,
                "in_degree": in_degree[f.rel_path],
                "out_degree": out_degree[f.rel_path],
                "is_entrypoint": p.is_entrypoint,
            }
        )

    edges = [{"source": s, "target": t} for s, t in sorted(edges_set)]

    # Smart "Start Here" reading order: entrypoints + high-centrality hubs + README
    scored: list[tuple[float, dict[str, Any], str]] = []
    for n in nodes:
        score = 0.0
        reasons: list[str] = []
        if n["id"].lower() == "readme.md":
            score += 50
            reasons.append("Project overview")
        if n["is_entrypoint"]:
            score += 35
            reasons.append("Entrypoint")
        if n["in_degree"] > 0:
            score += n["in_degree"] * 12
            reasons.append(f"Imported by {n['in_degree']} file(s)")
        if n["out_degree"] > 0:
            score += n["out_degree"] * 5
            reasons.append(f"Orchestrates {n['out_degree']} module(s)")
        if n["classes"] or n["functions"]:
            score += min(10, len(n["classes"]) * 2 + len(n["functions"]) * 0.5)
        if score > 0 and n["language"] not in ("JSON", "YAML", "TOML"):
            scored.append((score, n, " · ".join(reasons) or "Core module"))

    scored.sort(key=lambda item: (-item[0], item[1]["id"]))
    reading_order = [
        {
            "step": i + 1,
            "path": item[1]["id"],
            "language": item[1]["language"],
            "tokens": item[1]["tokens"],
            "reason": item[2],
        }
        for i, item in enumerate(scored[:8])
    ]

    folders = [
        {
            "name": name_k,
            "tokens": tok,
            "files": folder_files[name_k],
            "share": round((tok / total_tokens * 100.0), 1) if total_tokens else 0.0,
        }
        for name_k, tok in folder_tokens.most_common()
    ]

    languages = [
        {
            "name": lang,
            "tokens": tok,
            "files": lang_files[lang],
            "share": round((tok / total_tokens * 100.0), 1) if total_tokens else 0.0,
        }
        for lang, tok in lang_tokens.most_common()
    ]

    llm_map = build_llm_map(name, nodes, edges, reading_order, total_tokens)
    llm_map_tokens = estimate_tokens(llm_map)
    compression_pct = (
        round((1.0 - llm_map_tokens / total_tokens) * 100.0, 1) if total_tokens > 0 else 0.0
    )
    recommendations, suggested_ignore = build_recommendations(
        nodes, folders, total_tokens, llm_map_tokens
    )

    return {
        "repo_name": name,
        "summary": {
            "total_files": len(nodes),
            "total_lines": total_lines,
            "total_tokens": total_tokens,
            "total_edges": len(edges),
            "llm_map_tokens": llm_map_tokens,
            "compression_pct": max(0.0, compression_pct),
        },
        "languages": languages,
        "folders": folders,
        "reading_order": reading_order,
        "recommendations": recommendations,
        "suggested_ignore": suggested_ignore,
        "nodes": nodes,
        "edges": edges,
        "llm_map": llm_map,
    }


def build_recommendations(
    nodes: list[dict[str, Any]],
    folders: list[dict[str, Any]],
    total_tokens: int,
    llm_map_tokens: int,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Generate actionable, repo-specific token reduction tips and ignore patterns."""
    recs: list[dict[str, Any]] = []
    ignore_patterns: list[str] = []

    if total_tokens <= 0:
        return recs, ignore_patterns

    # 1. Generated / non-code heavy assets (HTML, JSON, lock-like data, docs)
    non_code = [
        n
        for n in nodes
        if n["language"] in ("HTML", "JSON", "YAML", "Markdown", "CSS", "SCSS")
        and n["tokens"] >= 800
    ]
    if non_code:
        non_code_tok = sum(n["tokens"] for n in non_code)
        non_code_pct = round((non_code_tok / total_tokens) * 100.0, 1)
        top_names = [n["id"] for n in sorted(non_code, key=lambda x: -x["tokens"])[:4]]
        ignore_patterns.extend(top_names)
        recs.append(
            {
                "id": "exclude-non-code",
                "severity": "high" if non_code_pct >= 20 else "medium",
                "title": "Exclude heavy generated/static files from AI context",
                "saving_tokens": non_code_tok,
                "saving_pct": non_code_pct,
                "detail": (
                    f"{len(non_code)} non-code/generated file(s) ({', '.join(top_names[:2])}) "
                    f"consume {non_code_pct}% of your repo tokens. Add them to .claudeignore / .cursorignore."
                ),
                "targets": [n["id"] for n in non_code],
            }
        )

    # 2. Monolithic / God-files (>18% of total tokens or >3500 tokens)
    heavy_code = [
        n
        for n in nodes
        if n["language"] not in ("HTML", "JSON", "YAML", "Markdown")
        and (n["token_share"] >= 18.0 or n["tokens"] >= 3500)
    ]
    if heavy_code:
        heavy_code.sort(key=lambda x: -x["tokens"])
        top = heavy_code[0]
        recs.append(
            {
                "id": "split-heavy-module",
                "severity": "high" if top["token_share"] >= 25 else "medium",
                "title": f"Refactor or scope-read oversized file: {top['label']}",
                "saving_tokens": round(top["tokens"] * 0.6),
                "saving_pct": round(top["token_share"] * 0.6, 1),
                "detail": (
                    f"{top['id']} alone is ~{top['tokens']:,} tokens ({top['token_share']}% of repo, {top['lines']} lines). "
                    "Ask your AI agent to read specific line ranges or split it into focused modules."
                ),
                "targets": [n["id"] for n in heavy_code[:3]],
            }
        )

    # 3. Heavy folder dominance
    if folders and folders[0]["share"] >= 45.0 and len(folders) > 1:
        f0 = folders[0]
        recs.append(
            {
                "id": "scope-folder",
                "severity": "medium",
                "title": f"Scope AI prompts outside `{f0['name']}/` when not editing it",
                "saving_tokens": f0["tokens"],
                "saving_pct": f0["share"],
                "detail": (
                    f"The `{f0['name']}` folder accounts for {f0['share']}% (~{f0['tokens']:,} tokens) across {f0['files']} file(s). "
                    "Restricting agent context to active working folders cuts prompt cost dramatically."
                ),
                "targets": [n["id"] for n in nodes if n["folder"] == f0["name"]],
            }
        )

    # 4. Compressed LLM Map strategy (always actionable)
    map_save = max(0, total_tokens - llm_map_tokens)
    map_pct = round((map_save / total_tokens) * 100.0, 1)
    recs.append(
        {
            "id": "use-llm-map",
            "severity": "tip",
            "title": "Start every new AI chat with RepoXRay's Compressed LLM Map",
            "saving_tokens": map_save,
            "saving_pct": map_pct,
            "detail": (
                f"Instead of indexing ~{total_tokens:,} raw tokens, paste `repoxray . --llm-map` (~{llm_map_tokens:,} tokens, -{map_pct}%). "
                "Let the agent open only the 1-2 files it actually needs to edit."
            ),
            "targets": [],
        }
    )

    # Deduplicate ignore patterns
    ignore_patterns = list(dict.fromkeys(ignore_patterns))
    return recs, ignore_patterns


def build_llm_map(
    repo_name: str,
    nodes: list[dict[str, Any]],
    edges: list[dict[str, Any]],
    reading_order: list[dict[str, Any]],
    total_tokens: int,
) -> str:
    """Build a compact, high-signal Markdown map for AI coding agents (75-90% fewer tokens)."""
    deps_by_src: dict[str, list[str]] = defaultdict(list)
    for e in edges:
        deps_by_src[e["source"]].append(e["target"])

    lines: list[str] = [
        f"# RepoXRay Compressed Map: {repo_name}",
        f"Files: {len(nodes)} | Full repo: ~{total_tokens:,} tokens | Internal edges: {len(edges)}",
        "",
    ]

    if reading_order:
        lines.append("## Recommended Reading Order")
        for r in reading_order[:6]:
            lines.append(f"{r['step']}. `{r['path']}` — {r['reason']} (~{r['tokens']:,} tok)")
        lines.append("")

    lines.append("## Module Signatures & Dependencies")
    for n in sorted(nodes, key=lambda x: (-x["in_degree"], -x["tokens"], x["id"]))[:120]:
        parts = [f"- `{n['id']}` ({n['language']}, {n['lines']}L, ~{n['tokens']} tok)"]
        if n["classes"]:
            parts.append(f"classes: {', '.join(n['classes'][:8])}")
        if n["functions"]:
            parts.append(f"fns: {', '.join(n['functions'][:10])}")
        if deps_by_src.get(n["id"]):
            parts.append(f"-> {', '.join(deps_by_src[n['id']][:6])}")
        lines.append(" | ".join(parts))

    return "\n".join(lines) + "\n"


def _detect_git_changed_files(root: Path) -> list[str]:
    """Return relative POSIX paths of modified/staged files in a git repository."""
    import subprocess

    changed: list[str] = []
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=str(root),
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if proc.returncode == 0:
            for line in proc.stdout.splitlines():
                if len(line) >= 4:
                    rel = line[3:].strip().strip('"').replace("\\", "/")
                    if " -> " in rel:
                        rel = rel.split(" -> ", 1)[1].strip()
                    if rel:
                        changed.append(rel)
    except OSError:
        return []
    return list(dict.fromkeys(changed))


def compute_blast_radius(
    report: dict[str, Any],
    targets: list[str] | None = None,
    root: Path | None = None,
) -> dict[str, Any]:
    """Compute direct and transitive reverse-dependency impact for target files (or git diff)."""
    nodes_by_id = {n["id"]: n for n in report["nodes"]}
    importers: dict[str, list[str]] = defaultdict(list)
    for e in report["edges"]:
        importers[e["target"]].append(e["source"])

    raw_targets = [t.replace("\\", "/").lstrip("./") for t in (targets or []) if t.strip()]
    source_mode = "explicit"
    if not raw_targets and root is not None:
        raw_targets = _detect_git_changed_files(root)
        source_mode = "git_status"

    matched_targets = [t for t in raw_targets if t in nodes_by_id]
    unmatched_targets = [t for t in raw_targets if t not in nodes_by_id]

    direct: set[str] = set()
    transitive: set[str] = set()
    visited: set[str] = set(matched_targets)
    frontier: list[tuple[str, int]] = [(t, 0) for t in matched_targets]

    while frontier:
        curr, depth = frontier.pop(0)
        for imp in importers.get(curr, []):
            if imp in visited:
                continue
            visited.add(imp)
            if depth == 0:
                direct.add(imp)
            else:
                transitive.add(imp)
            frontier.append((imp, depth + 1))

    affected_ids = matched_targets + sorted(direct) + sorted(transitive)
    affected_tokens = sum(nodes_by_id[nid]["tokens"] for nid in affected_ids if nid in nodes_by_id)
    total_tokens = report["summary"]["total_tokens"]
    share_pct = round((affected_tokens / total_tokens) * 100.0, 1) if total_tokens else 0.0

    impact_count = len(direct) + len(transitive)
    if impact_count >= 10 or share_pct >= 35.0:
        risk = "high"
    elif impact_count >= 3 or share_pct >= 12.0:
        risk = "medium"
    else:
        risk = "low"

    return {
        "repo_name": report["repo_name"],
        "source_mode": source_mode,
        "targets": matched_targets,
        "unmatched_targets": unmatched_targets,
        "direct_dependents": sorted(direct),
        "transitive_dependents": sorted(transitive),
        "total_affected_files": len(affected_ids),
        "affected_tokens": affected_tokens,
        "repo_token_share_pct": share_pct,
        "risk": risk,
        "recommended_files_to_read": [
            {"path": nid, "tokens": nodes_by_id[nid]["tokens"], "language": nodes_by_id[nid]["language"]}
            for nid in affected_ids
            if nid in nodes_by_id
        ],
    }
