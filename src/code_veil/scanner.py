"""Repository scanner with ignore rules."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from pathlib import Path

DEFAULT_IGNORE_DIRS = {
    ".coverage",
    ".eggs",
    ".git",
    ".hg",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    ".svn",
    ".venv",
    "__pycache__",
    "artifacts",
    "build",
    "coverage",
    "dist",
    "htmlcov",
    "node_modules",
    "reports",
    "venv",
}

IGNORE_FILE_NAMES = {".coverage"}

FIXTURES_PREFIX = ("tests", "fixtures")
FIXTURES_BUCKET = "tests/fixtures"
EGG_INFO_BUCKET = "*.egg-info"
UNSUPPORTED_EXTENSION_BUCKET = "unsupported_extension"
BINARY_OR_UNREADABLE_BUCKET = "binary_or_unreadable"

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
    exclusion_summary: dict[str, int]

    @property
    def excluded_paths_count(self) -> int:
        return len(self.exclusion_summary)


def scan_repository(root: Path, *, include_fixtures: bool = False) -> ScanResult:
    """Walk *root* and collect analyzable text files."""
    root = root.resolve()
    scanning_fixture_root = _is_fixture_scan_root(root)
    analyzed: list[ScannedFile] = []
    skipped: list[str] = []
    skip_buckets: list[str] = []

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        rel_parts = path.relative_to(root).parts
        exclusion_bucket = _exclusion_bucket(
            path,
            rel_parts=rel_parts,
            include_fixtures=include_fixtures,
            scanning_fixture_root=scanning_fixture_root,
        )
        if exclusion_bucket is not None:
            skipped.append(rel)
            skip_buckets.append(exclusion_bucket)
            continue
        if path.suffix.lower() not in TEXT_EXTENSIONS:
            skipped.append(rel)
            skip_buckets.append(UNSUPPORTED_EXTENSION_BUCKET)
            continue
        try:
            content = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            skipped.append(rel)
            skip_buckets.append(BINARY_OR_UNREADABLE_BUCKET)
            continue
        if "\0" in content:
            skipped.append(rel)
            skip_buckets.append(BINARY_OR_UNREADABLE_BUCKET)
            continue
        line_count = len(content.splitlines()) or (1 if content else 0)
        analyzed.append(ScannedFile(path=rel, line_count=line_count, content=content))

    return ScanResult(
        analyzed=tuple(analyzed),
        skipped=tuple(skipped),
        exclusion_summary=_summarize_skip_buckets(skip_buckets),
    )


def _summarize_skip_buckets(buckets: list[str]) -> dict[str, int]:
    return dict(sorted(Counter(buckets).items()))


def _is_fixture_scan_root(root: Path) -> bool:
    """True when the scan root is tests/fixtures or a path inside it."""
    parts = root.parts
    try:
        tests_index = parts.index("tests")
    except ValueError:
        return False
    return tests_index + 1 < len(parts) and parts[tests_index + 1] == "fixtures"


def _is_under_fixtures(rel_parts: tuple[str, ...]) -> bool:
    return len(rel_parts) >= 2 and rel_parts[0:2] == FIXTURES_PREFIX


def _exclusion_bucket(
    path: Path,
    *,
    rel_parts: tuple[str, ...],
    include_fixtures: bool,
    scanning_fixture_root: bool,
) -> str | None:
    if path.name in IGNORE_FILE_NAMES:
        return ".coverage"
    if not include_fixtures and not scanning_fixture_root and _is_under_fixtures(rel_parts):
        return FIXTURES_BUCKET
    for part in rel_parts:
        if part.endswith(".egg-info"):
            return EGG_INFO_BUCKET
    for part in rel_parts:
        if part in DEFAULT_IGNORE_DIRS:
            return part
    return None
