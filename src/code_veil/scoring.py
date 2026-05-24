"""Deterministic risk scoring."""

from __future__ import annotations

from code_veil.models import Finding, FindingCategory, RiskLabel, Severity

CATEGORY_WEIGHTS: dict[FindingCategory, int] = {
    FindingCategory.FAKE_MODULARITY: 25,
    FindingCategory.WRAPPER_INFLATION: 20,
    FindingCategory.DUPLICATE_INTENT: 20,
    FindingCategory.SHALLOW_ABSTRACTION: 15,
    FindingCategory.OVER_FRAGMENTATION: 10,
    FindingCategory.ARCHITECTURAL_CAMOUFLAGE: 10,
}

SEVERITY_MULTIPLIER: dict[Severity, float] = {
    Severity.LOW: 0.5,
    Severity.MEDIUM: 1.0,
    Severity.HIGH: 1.5,
}


def score_findings(findings: list[Finding]) -> tuple[int, RiskLabel]:
    """Return capped risk score and label from *findings*."""
    total = 0.0
    for finding in findings:
        base = CATEGORY_WEIGHTS.get(finding.category, 10)
        total += base * SEVERITY_MULTIPLIER[finding.severity] * finding.confidence
    score = min(100, int(round(total)))
    return score, label_for_score(score)


def label_for_score(score: int) -> RiskLabel:
    if score <= 29:
        return "low"
    if score <= 69:
        return "medium"
    return "high"
