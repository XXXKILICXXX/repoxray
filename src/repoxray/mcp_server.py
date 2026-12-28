"""Zero-dependency MCP (Model Context Protocol) stdio server for AI IDEs."""

from __future__ import annotations

import json
import sys
import traceback
from pathlib import Path
from typing import Any

from . import __version__
from .analyzer import analyze_repository, compute_blast_radius
from .html_renderer import render_html

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8", errors="replace")

TOOLS: list[dict[str, Any]] = [
    {
        "name": "repoxray_llm_map",
        "description": "Generate a 75-98% compressed architectural map of a repository (reading order, classes, functions, internal import edges) to save LLM context tokens.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Local repository directory path (default: '.').", "default": "."},
                "max_files": {"type": "integer", "default": 800},
            },
        },
    },
    {
        "name": "repoxray_token_audit",
        "description": "Audit token consumption by file and folder, return actionable token-reduction recommendations and ready-to-use .claudeignore/.cursorignore patterns.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "default": "."},
                "max_files": {"type": "integer", "default": 800},
                "top_n": {"type": "integer", "default": 25},
            },
        },
    },
    {
        "name": "repoxray_export_html",
        "description": "Generate a standalone interactive offline Treemap + Architecture Graph HTML workbench for a repository.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "default": "."},
                "out_path": {"type": "string", "default": "repoxray.html"},
                "max_files": {"type": "integer", "default": 800},
            },
        },
    },
    {
        "name": "repoxray_blast_radius",
        "description": "Compute direct and transitive reverse-dependency impact (blast radius) for given files or current git changes.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "default": "."},
                "targets": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Relative file paths to inspect. Omit to auto-detect modified files from git status.",
                },
                "max_files": {"type": "integer", "default": 800},
            },
        },
    },
]


def _handle_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    target = Path(args.get("path") or ".").resolve()
    if not target.exists() or not target.is_dir():
        return {"isError": True, "content": [{"type": "text", "text": f"Directory not found: {target}"}]}

    max_files = int(args.get("max_files", 800))
    report = analyze_repository(target, max_files=max_files)

    if name == "repoxray_llm_map":
        return {"content": [{"type": "text", "text": report["llm_map"]}]}

    if name == "repoxray_token_audit":
        top_n = int(args.get("top_n", 25))
        heaviest = sorted(report["nodes"], key=lambda n: -n["tokens"])[:top_n]
        payload = {
            "repo_name": report["repo_name"],
            "summary": report["summary"],
            "folders": report["folders"][:15],
            "recommendations": report["recommendations"],
            "suggested_ignore": report["suggested_ignore"],
            "heaviest_files": [
                {
                    "path": n["id"],
                    "language": n["language"],
                    "lines": n["lines"],
                    "tokens": n["tokens"],
                    "share_pct": n["token_share"],
                }
                for n in heaviest
            ],
        }
        return {"content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, indent=2)}]}

    if name == "repoxray_export_html":
        out = Path(args.get("out_path") or "repoxray.html").resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render_html(report), encoding="utf-8")
        return {
            "content": [
                {
                    "type": "text",
                    "text": json.dumps({"ok": True, "out_path": str(out), "summary": report["summary"]}),
                }
            ]
        }

    if name == "repoxray_blast_radius":
        targets = args.get("targets") or []
        impact = compute_blast_radius(report, targets=targets, root=target)
        return {"content": [{"type": "text", "text": json.dumps(impact, ensure_ascii=False, indent=2)}]}

    return {"isError": True, "content": [{"type": "text", "text": f"Unknown tool: {name}"}]}


def dispatch_mcp(req: dict[str, Any]) -> dict[str, Any] | None:
    req_id = req.get("id")
    method = req.get("method", "")
    params = req.get("params") or {}

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": params.get("protocolVersion", "2024-11-05"),
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "repoxray", "version": __version__},
            },
        }
    if method == "notifications/initialized":
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        try:
            res = _handle_tool(params.get("name", ""), params.get("arguments") or {})
            return {"jsonrpc": "2.0", "id": req_id, "result": res}
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "isError": True,
                    "content": [{"type": "text", "text": f"Error: {exc}\n{traceback.format_exc()}"}],
                },
            }
    if req_id is not None:
        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unsupported method: {method}"}}
    return None


def serve_mcp() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = dispatch_mcp(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=True) + "\n")
            sys.stdout.flush()
    return 0
