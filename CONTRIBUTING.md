# Contributing to RepoXRay

Contributions are welcome! Whether it's adding deeper AST parsers for more languages, improving the interactive graph layout, or optimizing LLM context compression, thank you for helping developers understand codebases faster.

## Local Setup

```bash
git clone https://github.com/XXXKILICXXX/repoxray.git
cd repoxray
pip install -e ".[dev]"
ruff check src tests
pytest -v
```

## Design Principles

1. **Zero external runtime dependencies** — pure Python standard library only so `repoxray` installs in under a second anywhere.
2. **Zero external CDNs** — generated HTML must work 100% offline via `file://`.
3. **Zero API keys required** — instant local static analysis, no cloud lock-in.
