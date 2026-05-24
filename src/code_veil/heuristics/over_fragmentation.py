"""Over-fragmentation heuristic."""

from __future__ import annotations

from code_veil.heuristics.base import Heuristic, HeuristicContext
from code_veil.models import EvidenceItem, Finding, FindingCategory, Severity


class OverFragmentationHeuristic(Heuristic):
    def analyze(self, context: HeuristicContext) -> list[Finding]:
        tiny = [f for f in context.files if f.path.endswith(".py") and f.line_count <= 8]
        if len(tiny) < 4:
            return []
        return [
            Finding(
                category=FindingCategory.OVER_FRAGMENTATION,
                severity=Severity.MEDIUM,
                confidence=min(0.8, 0.3 + 0.05 * len(tiny)),
                message="Many tiny files suggest fragmentation that may obscure overall flow.",
                evidence=[
                    EvidenceItem(path=f.path, detail=f"{f.line_count} lines") for f in tiny[:6]
                ],
            )
        ]
