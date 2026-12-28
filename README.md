<p align="center">
  <img src="assets/banner.svg" alt="RepoXRay banner" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/XXXKILICXXX/repoxray/actions/workflows/ci.yml">
    <img src="https://github.com/XXXKILICXXX/repoxray/actions/workflows/ci.yml/badge.svg" alt="CI Status" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License" />
  </a>
  <img src="https://img.shields.io/badge/python-3.10%2B-3776ab.svg" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/dependencies-0-10b981.svg" alt="Zero Dependencies" />
  <img src="https://img.shields.io/badge/OS-Windows%20%7C%20macOS%20%7C%20Linux-6366f1.svg" alt="Cross Platform" />
  <a href="https://www.tensorblock.co/mcp/servers/github-xxxkilicxxx-repoxray-8dd6d54d"><img src="https://mcp-index.tensorblock.co/v1/servers/github-xxxkilicxxx-repoxray-8dd6d54d/badge.svg" alt="Indexed on TensorBlock MCP Index" /></a>
</p>

<h3 align="center">
  Understand any GitHub repo — and see what's eating your LLM context window — in 2 seconds.
</h3>

<p align="center">
  <b>RepoXRay</b> turns any local directory or public GitHub URL into a self-contained, offline <b>WizTree-style Token Treemap</b>, <b>dependency flow graph</b>, <b>auto <code>.claudeignore</code>/<code>.cursorignore</code> generator</b>, <b>native MCP server (<code>repoxray --mcp</code>)</b>, and a <b>compressed AI context map</b> (75–98% fewer tokens).
</p>

---

## Why RepoXRay?

| Pain Point | Traditional Way | **With `repoxray`** |
| :--- | :--- | :--- |
| **"Where do I start reading this repo?"** | Manually click through 40 folders | **Smart "Start Here" reading order** ranked by entrypoints & centrality |
| **"What imports what?"** | `grep` across files and draw in your head | **Interactive force-directed dependency graph** (offline single HTML) |
| **"Why did my AI coding agent hit its token limit?"** | Guess which folder is huge | **Folder & file LLM Token Heatmap** + `128K / 200K / 1M` budget bar |
| **"Pasting the whole repo burns my quota"** | Dump raw files into prompt | **`--llm-map` compressed signatures + edges** (typically **75–90% smaller**) |
| **"Requires heavy setup & API keys"** | Install Node/Docker + pay OpenAI | **Pure Python stdlib · 0 dependencies · 0 API keys · runs offline** |

---

## Quick Start (10 Seconds)

### 🤖 Let Your AI Agent Install & Run It (Copy-Paste Prompt)

Using **Claude Code, Cursor, Antigravity, Windsurf, or Codex**? Just paste this into your AI chat:

```text
Install https://github.com/XXXKILICXXX/repoxray following its AI_SETUP.md (zero dependencies), run `repoxray . --llm-map` to map this repository, and generate an interactive `repoxray.html` architecture graph for me.
```

> Dedicated machine-readable guides included: [`llms.txt`](llms.txt) and [`AI_SETUP.md`](AI_SETUP.md).

### Install Manually

```bash
pip install git+https://github.com/XXXKILICXXX/repoxray.git
```

### Run on Any Local Repo or GitHub URL

```bash
# X-Ray the current folder and open the interactive graph in your browser
repoxray . --open

# X-Ray any public GitHub repository directly (auto shallow-clone + cleanup)
repoxray https://github.com/psf/requests --open

# Print a compressed AI context map straight to stdout (pipe into clipboard or an LLM)
repoxray . --llm-map

# Export full machine-readable JSON (great for CI, dashboards, or MCP tools)
repoxray . --json > report.json

# Run as a native MCP stdio server (for Claude Code, Cursor, Antigravity, Windsurf)
repoxray --mcp
```

### MCP Server Setup

**Claude Code (one command):**

```bash
claude mcp add repoxray -- repoxray --mcp
```

**Claude Desktop / Cursor / Windsurf / Antigravity (`mcp.json`):**

```json
{
  "mcpServers": {
    "repoxray": {
      "command": "repoxray",
      "args": ["--mcp"]
    }
  }
}
```

Exposed MCP tools:
- `repoxray_llm_map` — compressed architecture blueprint & symbol signatures (75–98% fewer tokens)
- `repoxray_token_audit` — folder/file token breakdown, context budget usage, and `.claudeignore` suggestions
- `repoxray_export_html` — generate a self-contained offline WizTree Token Treemap & dependency graph HTML report
- `repoxray_blast_radius` — direct & transitive reverse-dependency impact for target files or current `git status` changes

---

## What's Inside the Output?

1. **Interactive Architecture Graph (Zero-CDN Offline HTML)**
   - Drag nodes, zoom/pan, search by filename, language, class, or function.
   - Click any file to inspect **Incoming dependencies (Imported By)**, **Outgoing internal imports**, **Classes**, **Functions**, and **Token share**.
2. **LLM Context Budget Simulator & Token Heatmap**
   - Instantly see what percentage of a **128K**, **200K**, or **1M** token context window the repo consumes — and which folders are the heaviest.
3. **Smart "Start Here" Reading Order**
   - Automatically identifies `README.md`, entrypoints (`main.py`, `cli.py`, `index.ts`, `main.go`, `main.rs`), and the most-imported core modules.
4. **One-Click Compressed AI Context Map (`--llm-map`)**
   - Generates a high-signal Markdown blueprint of file paths, classes, functions, and internal dependency edges that fits comfortably in any AI coding assistant prompt.

---

## Multi-Language Support

- **Python** (native `ast` parser — classes, functions, sync/async defs, relative & absolute imports, `__main__` detection)
- **JavaScript / TypeScript / JSX / TSX** (`import` / `require`, classes, functions, arrow exports)
- **Go**, **Rust**, **Java**, **Kotlin**, **C#**, **C / C++**, **Ruby**, **PHP**, **Swift**, **Shell**, **SQL**, **HTML/CSS/JSON/YAML/TOML/Markdown**

---

## CLI Reference

```text
usage: repoxray [-h] [-o OUT] [--llm-map] [--json] [--mcp] [--open] [--max-files MAX_FILES] [-v] [target]

positional arguments:
  target                Local directory path or public Git URL (default: current directory).

options:
  -o, --out OUT         Output HTML file path (default: repoxray.html).
  --llm-map             Print the compressed AI context map to stdout.
  --json                Print full analysis report as JSON to stdout.
  --mcp                 Run RepoXRay as a native MCP stdio server (JSON-RPC 2.0).
  --blast-radius [FILE ...]
                        Compute reverse-dependency impact for given files (or git status).
  --open                Open the generated HTML X-Ray in your default browser.
  --max-files N         Maximum source files to scan (default: 800).
  -v, --version         Show program version.
```

---

## Development

```bash
git clone https://github.com/XXXKILICXXX/repoxray.git
cd repoxray
pip install -e ".[dev]"
ruff check src tests
pytest -v
```

---

## License

MIT © [XXXKILICXXX](https://github.com/XXXKILICXXX) — Contributions, language parsers, and PRs are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md).
