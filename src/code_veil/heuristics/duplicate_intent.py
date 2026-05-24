"""Duplicate intent heuristic."""

from __future__ import annotations

import re
from collections import defaultdict

from code_veil.heuristics.base import Heuristic, HeuristicContext
from code_veil.models import EvidenceItem, Finding, FindingCategory, Severity

_INTENT_WORDS = ("report", "summary", "render", "build", "generate", "adapter")


class DuplicateIntentHeuristic(Heuristic):
    def analyze(self, context: HeuristicContext) -> list[Finding]:
        buckets: dict[str, list[str]] = defaultdict(list)
        for file in context.files:
            if not file.path.endswith(".py"):
                continue
            stem = file.path.lower()
            for word in _INTENT_WORDS:
                if word in stem:
                    buckets[word].append(file.path)
            for match in re.findall(r"def (build_\w+|render_\w+|generate_\w+)", file.content):
                buckets[match.split("_", 1)[0]].append(f"{file.path}:{match}")
        duplicates = {k: v for k, v in buckets.items() if len(v) >= 2}
        if not duplicates:
            return []
        evidence: list[EvidenceItem] = []
        for word, paths in list(duplicates.items())[:3]:
            evidence.append(
                EvidenceItem(
                    path=paths[0], detail=f"shared intent '{word}' across {len(paths)} locations"
                )
            )
        return [
            Finding(
                category=FindingCategory.DUPLICATE_INTENT,
                severity=Severity.MEDIUM,
                confidence=0.65,
                message="Similar responsibilities under different names in multiple modules.",
                evidence=evidence,
            )
        ]
