"""Shallow abstraction heuristic."""

from __future__ import annotations

import re

from code_veil.heuristics.base import Heuristic, HeuristicContext
from code_veil.models import EvidenceItem, Finding, FindingCategory, Severity

_ABSTRACT = re.compile(r"class (\w*(Base|Abstract|Protocol)\w*)", re.IGNORECASE)


class ShallowAbstractionHeuristic(Heuristic):
    def analyze(self, context: HeuristicContext) -> list[Finding]:
        evidence: list[EvidenceItem] = []
        for file in context.files:
            if not file.path.endswith(".py"):
                continue
            path_lower = file.path.lower()
            if ("abstractions" in path_lower or "abstract" in path_lower) and file.line_count <= 20:
                evidence.append(
                    EvidenceItem(
                        path=file.path,
                        detail="abstraction module with minimal implementation",
                    )
                )
            for name in _ABSTRACT.findall(file.content):
                class_name = name[0]
                impl_count = sum(
                    1 for f in context.files if class_name.lower() in f.content.lower()
                )
                if impl_count <= 2 and file.line_count <= 30:
                    evidence.append(
                        EvidenceItem(
                            path=file.path, detail=f"abstraction {class_name} with limited depth"
                        )
                    )
        if not evidence:
            return []
        return [
            Finding(
                category=FindingCategory.SHALLOW_ABSTRACTION,
                severity=Severity.LOW,
                confidence=0.55,
                message="Abstractions may not separate concerns with meaningful boundaries.",
                evidence=evidence[:5],
            )
        ]
