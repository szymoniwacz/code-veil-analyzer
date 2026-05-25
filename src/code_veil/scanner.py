"""Repository scanner with ignore rules."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

DEFAULT_IGNORE_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "dist",
    "build",
    ".eggs",
    "artifacts",
    "reports",
}

TEXT_EXTENSIONS = {
    ".py",
    ".js",
    ".ts",
    ".tsx",
    ".jsx",
    ".rb",
    ".go",
    ".rs",
    ".java",
    ".kt",
    ".cs",
    ".cpp",
    ".c",
    ".h",
    ".md",
    ".yaml",
    ".yml",
    ".json",
    ".toml",
}


@dataclass(frozen=True)
class ScannedFile:
    path: str
    line_count: int
    content: str


@dataclass(frozen=True)
class ScanResult:
    analyzed: tuple[ScannedFile, ...]
    skipped: tuple[str, ...]


def scan_repository(root: Path) -> ScanResult:
    """Walk *root* and collect analyzable text files."""
    root = root.resolve()
    analyzed: list[ScannedFile] = []
    skipped: list[str] = []

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if _should_skip(path, root):
            skipped.append(rel)
            continue
        if path.suffix.lower() not in TEXT_EXTENSIONS:
            skipped.append(rel)
            continue
        try:
            content = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            skipped.append(rel)
            continue
        if "\0" in content:
            skipped.append(rel)
            continue
        line_count = len(content.splitlines()) or (1 if content else 0)
        analyzed.append(ScannedFile(path=rel, line_count=line_count, content=content))

    return ScanResult(analyzed=tuple(analyzed), skipped=tuple(skipped))


def _should_skip(path: Path, root: Path) -> bool:
    rel_parts = path.relative_to(root).parts
    return any(part in DEFAULT_IGNORE_DIRS for part in rel_parts)
