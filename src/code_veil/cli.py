"""CLI entrypoint for Code Veil Analyzer."""

from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import Annotated

import typer

from code_veil.ai.adapter import OpenAIAdapter
from code_veil.analyzer import analyze_path
from code_veil.models import Severity
from code_veil.renderers.json import render_json
from code_veil.renderers.text import render_text

app = typer.Typer(
    name="code-veil",
    help="Detect hidden maintainability risk and architectural illusions.",
    no_args_is_help=True,
    invoke_without_command=True,
)


class OutputFormat(StrEnum):
    TEXT = "text"
    JSON = "json"


@app.callback()
def main() -> None:
    """Code Veil Analyzer CLI."""


@app.command()
def analyze(
    path: Annotated[Path, typer.Argument(help="Repository or directory path to analyze.")],
    output_format: Annotated[
        OutputFormat,
        typer.Option("--format", help="Output format."),
    ] = OutputFormat.TEXT,
    output: Annotated[
        Path | None,
        typer.Option("--output", help="Write report to file instead of stdout."),
    ] = None,
    min_severity: Annotated[
        Severity | None,
        typer.Option("--min-severity", help="Filter findings by minimum severity."),
    ] = None,
    ai: Annotated[
        bool,
        typer.Option("--ai", help="Request optional OpenAI interpretation."),
    ] = False,
    include_fixtures: Annotated[
        bool,
        typer.Option(
            "--include-fixtures",
            help="Include tests/fixtures when analyzing a repository root.",
        ),
    ] = False,
) -> None:
    """Analyze a codebase for maintainability illusion signals."""
    report = analyze_path(path, include_fixtures=include_fixtures)
    if ai:
        interpretation = OpenAIAdapter().interpret(report)
        if interpretation is not None:
            report = report.model_copy(
                update={"ai_interpretation": interpretation.model_dump(mode="json")}
            )
        else:
            typer.echo("AI interpretation skipped (no client or API key).", err=True)
    if output_format == OutputFormat.JSON:
        content = render_json(report)
    else:
        content = render_text(report, min_severity=min_severity)
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(content, encoding="utf-8")
    else:
        typer.echo(content, nl=not content.endswith("\n"))
