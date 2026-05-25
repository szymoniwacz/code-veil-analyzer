"""Scoring tests."""

from code_veil.models import EvidenceItem, Finding, FindingCategory, Severity
from code_veil.scoring import label_for_score, score_findings


def _finding(category: FindingCategory, severity: Severity, confidence: float) -> Finding:
    return Finding(
        category=category,
        severity=severity,
        confidence=confidence,
        message="test",
        evidence=[EvidenceItem(path="a.py", detail="x")],
    )


def test_score_capped_at_100() -> None:
    findings = [
        _finding(FindingCategory.FAKE_MODULARITY, Severity.HIGH, 1.0),
        _finding(FindingCategory.WRAPPER_INFLATION, Severity.HIGH, 1.0),
        _finding(FindingCategory.DUPLICATE_INTENT, Severity.HIGH, 1.0),
        _finding(FindingCategory.SHALLOW_ABSTRACTION, Severity.HIGH, 1.0),
    ]
    score, _ = score_findings(findings)
    assert score == 100


def test_label_thresholds() -> None:
    assert label_for_score(0) == "low"
    assert label_for_score(29) == "low"
    assert label_for_score(30) == "medium"
    assert label_for_score(69) == "medium"
    assert label_for_score(70) == "high"
