"""CLI entrypoint for Code Veil Analyzer."""

from __future__ import annotations

from pathlib import Path

import typer

app = typer.Typer(
    name="code-veil",
    help="Detect hidden maintainability risk and architectural illusions.",
    no_args_is_help=True,
    invoke_without_command=True,
)


@app.callback()
def main() -> None:
    """Code Veil Analyzer CLI."""


@app.command()
def analyze(
    path: Path = typer.Argument(..., help="Repository or directory path to analyze."),
) -> None:
    """Analyze a codebase for maintainability illusion signals."""
    typer.echo(f"Analysis stub for {path}")
