"""Unit and end-to-end tests for repoxray."""

from __future__ import annotations

import json
from pathlib import Path

from repoxray.analyzer import analyze_repository
from repoxray.cli import main
from repoxray.html_renderer import render_html
from repoxray.mcp_server import dispatch_mcp


def _make_sample_repo(tmp_path: Path) -> Path:
    tmp_path.mkdir(parents=True, exist_ok=True)
    (tmp_path / "README.md").write_text("# Sample App\nDemo project.\n", encoding="utf-8")
    src = tmp_path / "src"
    src.mkdir()
    (src / "utils.py").write_text(
        "def helper(x: int) -> int:\n    return x * 2\n",
        encoding="utf-8",
    )
    (src / "app.py").write_text(
        "from src.utils import helper\n\nclass Engine:\n    def run(self):\n        return helper(21)\n\nif __name__ == '__main__':\n    Engine().run()\n",
        encoding="utf-8",
    )
    (src / "web.ts").write_text(
        "import { helper } from './utils';\nexport class Client {}\nexport const ping = () => true;\n",
        encoding="utf-8",
    )
    return tmp_path


def test_analyze_repository_graph_and_tokens(tmp_path: Path) -> None:
    repo = _make_sample_repo(tmp_path)
    report = analyze_repository(repo, repo_name="sample-app")

    assert report["repo_name"] == "sample-app"
    assert report["summary"]["total_files"] == 4
    assert report["summary"]["total_tokens"] > 0
    assert report["summary"]["total_edges"] >= 1

    edge_pairs = {(e["source"], e["target"]) for e in report["edges"]}
    assert ("src/app.py", "src/utils.py") in edge_pairs

    app_node = next(n for n in report["nodes"] if n["id"] == "src/app.py")
    assert "Engine" in app_node["classes"]
    assert "run" in app_node["functions"]
    assert app_node["is_entrypoint"] is True


def test_html_renderer_embeds_data(tmp_path: Path) -> None:
    repo = _make_sample_repo(tmp_path)
    report = analyze_repository(repo, repo_name="sample-app")
    html_out = render_html(report)

    assert "<!DOCTYPE html>" in html_out
    assert "sample-app" in html_out
    assert "Copy LLM Map" in html_out
    assert "src/app.py" in html_out


def test_cli_html_json_and_llm_map(tmp_path: Path, capsys) -> None:
    repo = _make_sample_repo(tmp_path / "repo")
    out_html = tmp_path / "xray.html"

    assert main([str(repo), "--out", str(out_html)]) == 0
    assert out_html.exists()
    assert "RepoXRay" in out_html.read_text(encoding="utf-8")
    capsys.readouterr()

    assert main([str(repo), "--json"]) == 0
    parsed = json.loads(capsys.readouterr().out)
    assert parsed["summary"]["total_files"] == 4

    assert main([str(repo), "--llm-map"]) == 0
    md = capsys.readouterr().out
    assert "# RepoXRay Compressed Map:" in md
    assert "src/app.py" in md


def test_mcp_server_protocol(tmp_path: Path) -> None:
    repo = _make_sample_repo(tmp_path / "mcp_repo")
    init = dispatch_mcp({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert init is not None
    assert init["result"]["serverInfo"]["name"] == "repoxray"

    tools = dispatch_mcp({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    assert tools is not None
    assert len(tools["result"]["tools"]) == 4

    call = dispatch_mcp(
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "repoxray_llm_map", "arguments": {"path": str(repo)}},
        }
    )
    assert call is not None
    assert "src/app.py" in call["result"]["content"][0]["text"]

    blast = dispatch_mcp(
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "repoxray_blast_radius",
                "arguments": {"path": str(repo), "targets": ["src/utils.py"]},
            },
        }
    )
    assert blast is not None
    blast_data = json.loads(blast["result"]["content"][0]["text"])
    assert "src/app.py" in blast_data["direct_dependents"]
    assert blast_data["total_affected_files"] >= 2
