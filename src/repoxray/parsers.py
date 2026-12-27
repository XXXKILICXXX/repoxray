"""Multi-language static symbol and import extractors (zero external dependencies)."""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass, field


@dataclass(slots=True)
class ParsedFile:
    classes: list[str] = field(default_factory=list)
    functions: list[str] = field(default_factory=list)
    imports: list[str] = field(default_factory=list)
    is_entrypoint: bool = False


_JS_IMPORT_RE = re.compile(
    r"""(?:import\s+[^'"]*?\s+from\s+['"]([^'"]+)['"]|import\s+['"]([^'"]+)['"]|require\(\s*['"]([^'"]+)['"]\s*\))"""
)
_JS_CLASS_RE = re.compile(r"\bclass\s+([A-Za-z_$][\w$]*)")
_JS_FUNC_RE = re.compile(
    r"(?:\bfunction\s+([A-Za-z_$][\w$]*)\s*\(|\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>)"
)

_GO_IMPORT_RE = re.compile(r'"([^"\n]+)"')
_GO_FUNC_RE = re.compile(r"\bfunc\s+(?:\([^)]*\)\s*)?([A-Za-z_]\w*)\s*\(")
_GO_TYPE_RE = re.compile(r"\btype\s+([A-Za-z_]\w*)\s+(?:struct|interface)\b")

_RUST_USE_RE = re.compile(r"\b(?:use|mod)\s+([A-Za-z0-9_:]+)")
_RUST_FN_RE = re.compile(r"\bfn\s+([A-Za-z_]\w*)")
_RUST_TYPE_RE = re.compile(r"\b(?:struct|enum|trait)\s+([A-Za-z_]\w*)")

_C_INCLUDE_RE = re.compile(r'#\s*include\s*[<"]([^>"]+)[>"]')
_JAVA_IMPORT_RE = re.compile(r"\bimport\s+(?:static\s+)?([A-Za-z0-9_.]+);")
_CLASS_GENERIC_RE = re.compile(r"\b(?:class|interface|struct|enum)\s+([A-Za-z_]\w*)")
_DEF_GENERIC_RE = re.compile(r"\b(?:def|func|function|fn)\s+([A-Za-z_]\w*)")


def _parse_python(content: str) -> ParsedFile:
    parsed = ParsedFile()
    try:
        tree = ast.parse(content)
    except SyntaxError:
        return parsed

    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            parsed.classes.append(node.name)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if not node.name.startswith("__"):
                parsed.functions.append(node.name)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                parsed.imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            prefix = "." * node.level
            mod = node.module or ""
            if mod:
                parsed.imports.append(f"{prefix}{mod}")
            else:
                for alias in node.names:
                    parsed.imports.append(f"{prefix}{alias.name}")

    if '__name__ == "__main__"' in content or "__name__ == '__main__'" in content:
        parsed.is_entrypoint = True

    return parsed


def _parse_js_ts(content: str) -> ParsedFile:
    parsed = ParsedFile()
    for m in _JS_IMPORT_RE.finditer(content):
        target = m.group(1) or m.group(2) or m.group(3)
        if target:
            parsed.imports.append(target)
    parsed.classes.extend(_JS_CLASS_RE.findall(content))
    for m in _JS_FUNC_RE.finditer(content):
        fn = m.group(1) or m.group(2)
        if fn:
            parsed.functions.append(fn)
    return parsed


def _parse_go(content: str) -> ParsedFile:
    parsed = ParsedFile()
    for block in re.findall(r"import\s*\((.*?)\)", content, flags=re.DOTALL):
        parsed.imports.extend(_GO_IMPORT_RE.findall(block))
    for single in re.findall(r'import\s+"([^"]+)"', content):
        parsed.imports.append(single)
    parsed.classes.extend(_GO_TYPE_RE.findall(content))
    parsed.functions.extend(_GO_FUNC_RE.findall(content))
    if "func main(" in content:
        parsed.is_entrypoint = True
    return parsed


def _parse_rust(content: str) -> ParsedFile:
    parsed = ParsedFile()
    parsed.imports.extend(_RUST_USE_RE.findall(content))
    parsed.classes.extend(_RUST_TYPE_RE.findall(content))
    parsed.functions.extend(_RUST_FN_RE.findall(content))
    if "fn main(" in content:
        parsed.is_entrypoint = True
    return parsed


def parse_file(language: str, content: str, rel_path: str) -> ParsedFile:
    """Extract classes, functions, imports, and entrypoint hints for a source file."""
    if language == "Python":
        parsed = _parse_python(content)
    elif language in ("JavaScript", "TypeScript"):
        parsed = _parse_js_ts(content)
    elif language == "Go":
        parsed = _parse_go(content)
    elif language == "Rust":
        parsed = _parse_rust(content)
    else:
        parsed = ParsedFile()
        if language in ("C", "C++", "C/C++"):
            parsed.imports.extend(_C_INCLUDE_RE.findall(content))
        elif language in ("Java", "Kotlin", "C#"):
            parsed.imports.extend(_JAVA_IMPORT_RE.findall(content))
        parsed.classes.extend(_CLASS_GENERIC_RE.findall(content))
        parsed.functions.extend(_DEF_GENERIC_RE.findall(content))

    lower = rel_path.lower()
    if any(
        lower.endswith(s)
        for s in (
            "main.py",
            "cli.py",
            "app.py",
            "server.py",
            "index.ts",
            "index.js",
            "main.ts",
            "main.go",
            "main.rs",
            "__main__.py",
        )
    ):
        parsed.is_entrypoint = True

    # Deduplicate preserving order
    parsed.classes = list(dict.fromkeys(parsed.classes))[:30]
    parsed.functions = list(dict.fromkeys(parsed.functions))[:40]
    parsed.imports = list(dict.fromkeys(parsed.imports))[:40]
    return parsed
