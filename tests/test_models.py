"""Report model tests."""

from code_veil.models import AnalysisReport, Finding, FindingCategory, ReportSummary, Severity


def test_report_model_fields() -> None:
    report = AnalysisReport(
        analyzed_path="/tmp/project",
        summary=ReportSummary(
            files_analyzed=1,
            files_skipped=0,
            findings_count=0,
            excluded_paths_count=0,
            exclusion_summary={},
        ),
        risk_score=0,
        risk_label="low",
        findings=[],
    )
    assert report.tool == "code-veil-analyzer"
    assert report.version == "0.1.0"


def test_finding_model() -> None:
    finding = Finding(
        category=FindingCategory.WRAPPER_INFLATION,
        severity=Severity.MEDIUM,
        confidence=0.7,
        message="Example",
        evidence=[{"path": "a.py", "detail": "delegates only"}],
    )
    assert finding.category == FindingCategory.WRAPPER_INFLATION
