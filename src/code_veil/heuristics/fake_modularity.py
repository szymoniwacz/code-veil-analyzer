"""Fake modularity heuristic."""

from __future__ import annotations

import re

from code_veil.heuristics.base import Heuristic, HeuristicContext
from code_veil.models import EvidenceItem, Finding, FindingCategory, Severity

_PASS_THROUGH = re.compile(r"^\s*return\s+\w+\.\w+\(", re.MULTILINE)
_ROLE_NAMES = re.compile(r"(Manager|Handler|Service|Processor|Controller)", re.IGNORECASE)


class FakeModularityHeuristic(Heuristic):
    def analyze(self, context: HeuristicContext) -> list[Finding]:
        candidates: list[tuple[str, int]] = []
        for file in context.files:
            if not file.path.endswith(".py"):
                continue
            passthroughs = len(_PASS_THROUGH.findall(file.content))
            roles = len(_ROLE_NAMES.findall(file.content))
            if file.line_count <= 25 and (passthroughs >= 2 or roles >= 2):
                candidates.append((file.path, passthroughs + roles))
        if len(candidates) < 2:
            return []
        evidence = [
            EvidenceItem(path=path, detail=f"thin module with delegation signals ({score})")
            for path, score in candidates[:5]
        ]
        return [
            Finding(
                category=FindingCategory.FAKE_MODULARITY,
                severity=Severity.MEDIUM,
                confidence=min(0.9, 0.4 + 0.1 * len(candidates)),
                message="Modules split orchestration without clear responsibility boundaries.",
                evidence=evidence,
            )
        ]
