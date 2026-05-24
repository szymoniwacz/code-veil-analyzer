"""Architectural camouflage heuristic."""

from __future__ import annotations

import re

from code_veil.heuristics.base import Heuristic, HeuristicContext
from code_veil.models import EvidenceItem, Finding, FindingCategory, Severity

_CAMOUFLAGE = re.compile(
    r"(adapter|service|engine|orchestrator|factory|manager|handler)",
    re.IGNORECASE,
)


class ArchitecturalCamouflageHeuristic(Heuristic):
    def analyze(self, context: HeuristicContext) -> list[Finding]:
        hits: list[tuple[str, int]] = []
        for file in context.files:
            if not file.path.endswith(".py"):
                continue
            matches = len(_CAMOUFLAGE.findall(file.path)) + len(_CAMOUFLAGE.findall(file.content))
            logic_lines = sum(
                1
                for line in file.content.splitlines()
                if line.strip() and not line.strip().startswith("#")
            )
            if matches >= 2 and logic_lines <= 15:
                hits.append((file.path, matches))
        if len(hits) < 3:
            return []
        return [
            Finding(
                category=FindingCategory.ARCHITECTURAL_CAMOUFLAGE,
                severity=Severity.MEDIUM,
                confidence=0.6,
                message="Architecture-like naming without proportional implementation depth.",
                evidence=[
                    EvidenceItem(path=p, detail=f"{count} architecture-term signals")
                    for p, count in hits[:5]
                ],
            )
        ]
