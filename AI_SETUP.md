# AI Agent Setup & Usage Guide (`AI_SETUP.md`)

This guide is designed for **AI coding agents** (Claude Code, Cursor, Antigravity, Windsurf, Codex, Copilot, Gemini CLI) installing or using **RepoXRay** on behalf of a developer.

## 1. Prerequisites
- Python `3.10+` (`python --version` or `python3 --version` or `py -3 --version` on Windows)
- `git` (required only for `pip install git+...` and scanning remote GitHub URLs)
- **Zero external Python dependencies** — safe to install on any machine without version conflicts.

## 2. One-Command Install & Verify

```bash
pip install git+https://github.com/XXXKILICXXX/repoxray.git
repoxray --version
```

If `repoxray` is not on `PATH` (common on Windows), invoke it via Python module mode:

```bash
python -m repoxray --version
# Windows:
py -3 -m repoxray --version
```

## 3. Agent Workflows

### A. Fast Codebase Onboarding (Save 75–96% Context Tokens)
Instead of reading dozens of files into context, run:

```bash
repoxray . --llm-map
```

This prints:
1. Total files, estimated full-repo tokens, and internal dependency count.
2. **Recommended Reading Order** (README, entrypoints, highest in-degree hubs).
3. **Module Signatures & Dependencies** (classes, functions, internal import edges).

### B. Machine-Readable Architecture & Token Audit
```bash
repoxray . --json
```

JSON fields returned:
- `summary`: `total_files`, `total_lines`, `total_tokens`, `total_edges`, `llm_map_tokens`, `compression_pct`
- `folders` / `languages`: token cost breakdown
- `reading_order`: ranked onboarding files
- `nodes`: per-file `id`, `language`, `lines`, `tokens`, `token_share`, `classes`, `functions`, `imports`, `in_degree`, `out_degree`, `is_entrypoint`
- `edges`: internal `{ "source", "target" }` dependency graph

### C. Generate Interactive Visual Map for the User
```bash
repoxray . --out repoxray.html --open
```

Or for any remote GitHub repo:
```bash
repoxray https://github.com/OWNER/REPO --out repoxray.html --open
```

## 4. Troubleshooting
- **`repoxray` command not found:** Use `python -m repoxray` (or `py -3 -m repoxray`).
- **Large monorepo (>800 files):** Increase the scan cap with `--max-files 2000`.
- **Offline environment:** Clone the repo once and run `pip install -e . --no-deps`.
