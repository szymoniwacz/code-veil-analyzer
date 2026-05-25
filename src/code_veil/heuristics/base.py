"""Heuristic base types."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from code_veil.models import Finding
from code_veil.scanner import ScannedFile


@dataclass(frozen=True)
class HeuristicContext:
    files: tuple[ScannedFile, ...]


class Heuristic(ABC):
    @abstractmethod
    def analyze(self, context: HeuristicContext) -> list[Finding]:
        """Return deterministic findings for the scanned files."""
