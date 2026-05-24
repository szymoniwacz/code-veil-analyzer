"""Analyzer orchestration."""

from __future__ import annotations

from pathlib import Path

from code_veil.heuristics import run_heuristics
from code_veil.models import AnalysisReport, Finding, ReportSummary
from code_veil.scanner import scan_repository
from code_veil.scoring import score_findings


def analyze_path(path: Path) -> AnalysisReport:
    """Run deterministic analysis on *path*."""
    scan = scan_repository(path)
    findings: list[Finding] = run_heuristics(scan.analyzed)
    risk_score, risk_label = score_findings(findings)
    return AnalysisReport(
        analyzed_path=str(path.resolve()),
        summary=ReportSummary(
            files_analyzed=len(scan.analyzed),
            files_skipped=len(scan.skipped),
            findings_count=len(findings),
        ),
        risk_score=risk_score,
        risk_label=risk_label,
        findings=findings,
    )
