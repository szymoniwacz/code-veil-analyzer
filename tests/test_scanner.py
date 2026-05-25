"""Scanner tests."""

from pathlib import Path

from typer.testing import CliRunner

from code_veil.analyzer import analyze_path
from code_veil.cli import app
from code_veil.scanner import scan_repository

FIXTURES = Path(__file__).parent / "fixtures"
REPO_ROOT = Path(__file__).resolve().parents[1]
runner = CliRunner()


def test_scanner_groups_skipped_by_bucket(tmp_path: Path) -> None:
    (tmp_path / "main.py").write_text("print('ok')\n")
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "a").write_text("x\n")
    (tmp_path / ".git" / "b").write_text("y\n")
    (tmp_path / ".venv").mkdir()
    (tmp_path / ".venv" / "lib.py").write_text("z = 1\n")
    (tmp_path / "data.bin").write_bytes(b"\x00\x01")

    result = scan_repository(tmp_path)

    assert len(result.skipped) == 4
    assert result.exclusion_summary[".git"] == 2
    assert result.exclusion_summary[".venv"] == 1
    assert result.exclusion_summary["unsupported_extension"] == 1
    assert result.excluded_paths_count == len(result.exclusion_summary)
    assert sum(result.exclusion_summary.values()) == len(result.skipped)


def test_scanner_skips_ignored_directories(tmp_path: Path) -> None:
    (tmp_path / "main.py").write_text("print('ok')\n")
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "config").write_text("[core]\n")
    (tmp_path / ".venv").mkdir()
    (tmp_path / ".venv" / "lib.py").write_text("x = 1\n")
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "pkg.js").write_text("export {}\n")
    (tmp_path / "htmlcov").mkdir()
    (tmp_path / "htmlcov" / "index.html").write_text("<html></html>\n")
    (tmp_path / "pkg.egg-info").mkdir()
    (tmp_path / "pkg.egg-info" / "PKG-INFO").write_text("name\n")

    result = scan_repository(tmp_path)

    assert len(result.analyzed) == 1
    assert result.analyzed[0].path == "main.py"
    assert any(".git" in s for s in result.skipped)
    assert any(".venv" in s for s in result.skipped)
    assert any("node_modules" in s for s in result.skipped)
    assert any("htmlcov" in s for s in result.skipped)
    assert any("egg-info" in s for s in result.skipped)


def test_scanner_skips_binary_files(tmp_path: Path) -> None:
    (tmp_path / "data.bin").write_bytes(b"\x00\x01\x02")
    (tmp_path / "readme.md").write_text("# ok\n")

    result = scan_repository(tmp_path)

    assert len(result.analyzed) == 1
    assert result.analyzed[0].path == "readme.md"
    assert "data.bin" in result.skipped


def test_scanner_excludes_fixtures_by_default_for_repo_root() -> None:
    result = scan_repository(REPO_ROOT)

    assert not any(f.path.startswith("tests/fixtures/") for f in result.analyzed)
    assert any(s.startswith("tests/fixtures/") for s in result.skipped)
    assert result.exclusion_summary.get("tests/fixtures", 0) > 0


def test_scanner_includes_fixtures_when_flag_set() -> None:
    result = scan_repository(REPO_ROOT, include_fixtures=True)

    assert any(f.path.startswith("tests/fixtures/") for f in result.analyzed)


def test_direct_fixture_scan_still_works() -> None:
    result = scan_repository(FIXTURES / "illusion_project")

    assert result.analyzed
    assert all(not p.startswith("tests/fixtures/") for p in (f.path for f in result.analyzed))


def test_self_analysis_excludes_fixture_findings_by_default() -> None:
    report = analyze_path(REPO_ROOT)
    fixture_evidence = [
        item.path
        for finding in report.findings
        for item in finding.evidence
        if "tests/fixtures/" in item.path
    ]
    assert not fixture_evidence


def test_include_fixtures_cli_flag() -> None:
    result = runner.invoke(
        app,
        ["analyze", str(REPO_ROOT), "--include-fixtures", "--format", "json"],
    )
    assert result.exit_code == 0
    assert "tests/fixtures/" in result.output
