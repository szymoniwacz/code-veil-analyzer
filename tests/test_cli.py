"""CLI smoke tests."""

from typer.testing import CliRunner

from code_veil.cli import app

runner = CliRunner()


def test_help() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "analyze" in result.output


def test_analyze_stub(tmp_path) -> None:
    (tmp_path / "sample.py").write_text("print('ok')\n")
    result = runner.invoke(app, ["analyze", str(tmp_path)])
    assert result.exit_code == 0
    assert "Risk score" in result.output
