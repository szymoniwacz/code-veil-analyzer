"""Rich text report renderer."""

from __future__ import annotations

from io import StringIO

from rich.console import Console

from code_veil.models import AnalysisReport, Finding, Severity


def render_text(report: AnalysisReport, min_severity: Severity | None = None) -> str:
    buffer = StringIO()
    console = Console(file=buffer, force_terminal=False, width=100)
    findings = _filter_findings(report.findings, min_severity)

    console.print(f"[bold]Code Veil Analysis[/bold] — {report.analyzed_path}")
    console.print(f"Risk score: {report.risk_score} ({report.risk_label})")
    console.print(
        f"Files analyzed: {report.summary.files_analyzed} | "
        f"skipped: {report.summary.files_skipped} | "
        f"findings: {len(findings)}"
    )
    console.print()
    if not findings:
        console.print("No findings at the selected severity threshold.")
        return buffer.getvalue()

    for finding in findings:
        console.print(f"[bold]{finding.category.value}[/bold] ({finding.severity.value})")
        console.print(f"  {finding.message}")
        for item in finding.evidence[:3]:
            console.print(f"  - {item.path}: {item.detail}")
        console.print()
    return buffer.getvalue()


def _filter_findings(
    findings: list[Finding], min_severity: Severity | None
) -> list[Finding]:
    if min_severity is None:
        return findings
    order = {Severity.LOW: 0, Severity.MEDIUM: 1, Severity.HIGH: 2}
    threshold = order[min_severity]
    return [f for f in findings if order[f.severity] >= threshold]
