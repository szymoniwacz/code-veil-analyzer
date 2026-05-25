"""Scanner tests."""

from pathlib import Path

from code_veil.scanner import scan_repository


def test_scanner_skips_ignored_directories(tmp_path: Path) -> None:
    (tmp_path / "main.py").write_text("print('ok')\n")
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "config").write_text("[core]\n")
    (tmp_path / ".venv").mkdir()
    (tmp_path / ".venv" / "lib.py").write_text("x = 1\n")
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "pkg.js").write_text("export {}\n")

    result = scan_repository(tmp_path)

    assert len(result.analyzed) == 1
    assert result.analyzed[0].path == "main.py"
    assert any(".git" in s for s in result.skipped)
    assert any(".venv" in s for s in result.skipped)
    assert any("node_modules" in s for s in result.skipped)


def test_scanner_skips_binary_files(tmp_path: Path) -> None:
    (tmp_path / "data.bin").write_bytes(b"\x00\x01\x02")
    (tmp_path / "readme.md").write_text("# ok\n")

    result = scan_repository(tmp_path)

    assert len(result.analyzed) == 1
    assert result.analyzed[0].path == "readme.md"
    assert "data.bin" in result.skipped
