"""Command-line interface for repoxray."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import webbrowser
from pathlib import Path

from . import __version__
from .analyzer import analyze_repository, compute_blast_radius
from .html_renderer import render_html
from .mcp_server import serve_mcp


def _is_git_url(target: str) -> bool:
    return target.startswith(("https://", "http://", "git@", "ssh://"))


def _clone_temp(url: str) -> tuple[Path, str]:
    tmp = Path(tempfile.mkdtemp(prefix="repoxray_"))
    repo_name = url.rstrip("/").split("/")[-1]
    if repo_name.endswith(".git"):
        repo_name = repo_name[:-4]
    dest = tmp / (repo_name or "repo")
    subprocess.run(
        ["git", "clone", "--depth", "1", "--quiet", url, str(dest)],
        check=True,
    )
    return tmp, repo_name or "repo"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="repoxray",
        description="X-Ray any codebase into an interactive architecture graph, LLM token heatmap, and compressed AI context map.",
    )
    parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="Local directory path or public Git URL (default: current directory).",
    )
    parser.add_argument(
        "-o",
        "--out",
        default="repoxray.html",
        help="Output HTML file path (default: repoxray.html).",
    )
    parser.add_argument(
        "--llm-map",
        action="store_true",
        help="Print the compressed AI context map to stdout instead of writing HTML.",
    )
    parser.add_argument(
        "--json",
        dest="as_json",
        action="store_true",
        help="Print full analysis report as JSON to stdout.",
    )
    parser.add_argument(
        "--open",
        dest="open_browser",
        action="store_true",
        help="Open the generated HTML X-Ray in your default browser.",
    )
    parser.add_argument(
        "--max-files",
        type=int,
        default=800,
        help="Maximum source files to scan (default: 800).",
    )
    parser.add_argument(
        "--mcp",
        action="store_true",
        help="Run as a Model Context Protocol (MCP) stdio server for Claude Desktop, Cursor, Antigravity & Windsurf.",
    )
    parser.add_argument(
        "--blast-radius",
        nargs="*",
        metavar="FILE",
        help="Compute reverse-dependency impact (blast radius) for given files, or auto-detect from git status when omitted.",
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"repoxray {__version__}",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.mcp:
        return serve_mcp()

    tmp_dir: Path | None = None
    try:
        if _is_git_url(args.target):
            tmp_dir, repo_name = _clone_temp(args.target)
            target_path = tmp_dir / repo_name
        else:
            target_path = Path(args.target).resolve()
            if not target_path.exists() or not target_path.is_dir():
                print(f"Error: directory not found: {args.target}", file=sys.stderr)
                return 2
            repo_name = target_path.name

        report = analyze_repository(target_path, repo_name=repo_name, max_files=args.max_files)

        if args.blast_radius is not None:
            impact = compute_blast_radius(report, targets=args.blast_radius, root=target_path)
            print(json.dumps(impact, ensure_ascii=False, indent=2))
            return 0

        if args.as_json:
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return 0

        if args.llm_map:
            print(report["llm_map"], end="")
            return 0

        out_path = Path(args.out).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(render_html(report), encoding="utf-8")

        s = report["summary"]
        print(
            f"RepoXRay complete -> {out_path}\n"
            f"  Files: {s['total_files']} | Lines: {s['total_lines']:,} | Edges: {s['total_edges']}\n"
            f"  Full repo: ~{s['total_tokens']:,} tokens | Compressed LLM Map: ~{s['llm_map_tokens']:,} tokens (-{s['compression_pct']}%)"
        )

        if args.open_browser:
            webbrowser.open(out_path.as_uri())

        return 0
    finally:
        if tmp_dir and tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)
