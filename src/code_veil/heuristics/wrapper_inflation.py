"""Wrapper inflation heuristic."""

from __future__ import annotations

import re

from code_veil.heuristics.base import Heuristic, HeuristicContext
from code_veil.models import EvidenceItem, Finding, FindingCategory, Severity

_WRAPPER_DIR = re.compile(r"(^|/)wrappers/", re.IGNORECASE)
_ONE_LINER_DEF = re.compile(r"^\s*def \w+\([^)]*\):\s*\n\s*return ", re.MULTILINE)


class WrapperInflationHeuristic(Heuristic):
    def analyze(self, context: HeuristicContext) -> list[Finding]:
        hits: list[str] = []
        for file in context.files:
            if not file.path.endswith(".py"):
                continue
            in_wrapper = bool(_WRAPPER_DIR.search(file.path))
            one_liners = len(_ONE_LINER_DEF.findall(file.content))
            if in_wrapper or one_liners >= 3:
                hits.append(file.path)
        if len(hits) < 2:
            return []
        return [
            Finding(
                category=FindingCategory.WRAPPER_INFLATION,
                severity=Severity.MEDIUM,
                confidence=min(0.85, 0.35 + 0.08 * len(hits)),
                message="Wrapper layers add naming without meaningful transformation.",
                evidence=[EvidenceItem(path=p, detail="delegation-heavy module") for p in hits[:5]],
            )
        ]
