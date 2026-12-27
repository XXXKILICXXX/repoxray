"""Fast, zero-dependency repository file scanner with smart ignore rules and token estimation."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

IGNORED_DIRS = frozenset(
    {
        ".git",
        ".hg",
        ".svn",
        ".idea",
        ".vscode",
        ".vs",
        ".pytest_cache",
        ".ruff_cache",
        ".mypy_cache",
        ".tox",
        ".nox",
        ".venv",
        "venv",
        "env",
        "__pycache__",
        "node_modules",
        "bower_components",
        "dist",
        "build",
        "out",
        "target",
        "bin",
        "obj",
        ".next",
        ".nuxt",
        ".svelte-kit",
        "coverage",
        "htmlcov",
        "vendor",
        "third_party",
        ".eggs",
    }
)

IGNORED_FILES = frozenset(
    {
        "package-lock.json",
        "yarn.lock",
        "pnpm-lock.yaml",
        "poetry.lock",
        "cargo.lock",
        "composer.lock",
        "gemfile.lock",
        "go.sum",
        ".ds_store",
        "thumbs.db",
    }
)

LANG_BY_EXT: dict[str, str] = {
    ".py": "Python",
    ".pyi": "Python",
    ".js": "JavaScript",
    ".mjs": "JavaScript",
    ".cjs": "JavaScript",
    ".jsx": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".go": "Go",
    ".rs": "Rust",
    ".java": "Java",
    ".kt": "Kotlin",
    ".cs": "C#",
    ".c": "C",
    ".h": "C/C++",
    ".cpp": "C++",
    ".cc": "C++",
    ".hpp": "C++",
    ".rb": "Ruby",
    ".php": "PHP",
    ".swift": "Swift",
    ".scala": "Scala",
    ".sh": "Shell",
    ".ps1": "PowerShell",
    ".sql": "SQL",
    ".html": "HTML",
    ".css": "CSS",
    ".scss": "SCSS",
    ".json": "JSON",
    ".yaml": "YAML",
    ".yml": "YAML",
    ".toml": "TOML",
    ".md": "Markdown",
    ".dockerfile": "Docker",
}

MAX_FILE_BYTES = 512 * 1024  # 512 KB per source file


@dataclass(slots=True)
class ScannedFile:
    rel_path: str
    language: str
    size_bytes: int
    lines: int
    tokens: int
    content: str


def estimate_tokens(text: str) -> int:
    """Fast, model-agnostic token estimator (~3.8 chars/token for mixed code)."""
    if not text:
        return 0
    return max(1, round(len(text) / 3.8))


def detect_language(path: Path) -> str | None:
    name_lower = path.name.lower()
    if name_lower == "dockerfile":
        return "Docker"
    if name_lower == "makefile":
        return "Makefile"
    return LANG_BY_EXT.get(path.suffix.lower())


def _is_likely_binary(raw: bytes) -> bool:
    if not raw:
        return False
    return b"\x00" in raw[:4096]


def scan_repository(root: Path, max_files: int = 800) -> list[ScannedFile]:
    """Walk a repository root and return text source files with line & token metrics."""
    root = root.resolve()
    files: list[ScannedFile] = []

    for dirpath_str, dirnames, filenames in os.walk(root):
        dirpath = Path(dirpath_str)
        dirnames[:] = sorted(
            d
            for d in dirnames
            if d not in IGNORED_DIRS and not d.endswith(".egg-info")
        )
        for fname in sorted(filenames):
            if len(files) >= max_files:
                return files
            if fname.lower() in IGNORED_FILES:
                continue
            full = dirpath / fname
            lang = detect_language(full)
            if not lang:
                continue
            try:
                size = full.stat().st_size
            except OSError:
                continue
            if size > MAX_FILE_BYTES:
                continue
            try:
                raw = full.read_bytes()
            except OSError:
                continue
            if _is_likely_binary(raw):
                continue
            text = raw.decode("utf-8", errors="replace")
            rel = full.relative_to(root).as_posix()
            lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
            files.append(
                ScannedFile(
                    rel_path=rel,
                    language=lang,
                    size_bytes=size,
                    lines=lines,
                    tokens=estimate_tokens(text),
                    content=text,
                )
            )

    return files
