"""Registered maintainability heuristics."""

from __future__ import annotations

from code_veil.heuristics.architectural_camouflage import ArchitecturalCamouflageHeuristic
from code_veil.heuristics.base import Heuristic, HeuristicContext
from code_veil.heuristics.duplicate_intent import DuplicateIntentHeuristic
from code_veil.heuristics.fake_modularity import FakeModularityHeuristic
from code_veil.heuristics.over_fragmentation import OverFragmentationHeuristic
from code_veil.heuristics.shallow_abstraction import ShallowAbstractionHeuristic
from code_veil.heuristics.wrapper_inflation import WrapperInflationHeuristic
from code_veil.models import Finding
from code_veil.scanner import ScannedFile

ALL_HEURISTICS: tuple[Heuristic, ...] = (
    FakeModularityHeuristic(),
    WrapperInflationHeuristic(),
    DuplicateIntentHeuristic(),
    ShallowAbstractionHeuristic(),
    OverFragmentationHeuristic(),
    ArchitecturalCamouflageHeuristic(),
)


def run_heuristics(files: tuple[ScannedFile, ...]) -> list[Finding]:
    context = HeuristicContext(files=files)
    findings: list[Finding] = []
    for heuristic in ALL_HEURISTICS:
        findings.extend(heuristic.analyze(context))
    return findings
