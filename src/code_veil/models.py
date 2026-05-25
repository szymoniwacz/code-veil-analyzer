"""Pydantic models for analysis reports."""

from __future__ import annotations

from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, Field

from code_veil import __version__


class FindingCategory(StrEnum):
    FAKE_MODULARITY = "fake_modularity"
    WRAPPER_INFLATION = "wrapper_inflation"
    DUPLICATE_INTENT = "duplicate_intent"
    SHALLOW_ABSTRACTION = "shallow_abstraction"
    ARCHITECTURAL_CAMOUFLAGE = "architectural_camouflage"
    OVER_FRAGMENTATION = "over_fragmentation"


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class EvidenceItem(BaseModel):
    path: str
    detail: str


class Finding(BaseModel):
    category: FindingCategory
    severity: Severity
    confidence: float = Field(ge=0.0, le=1.0)
    message: str
    evidence: list[EvidenceItem]


class ReportSummary(BaseModel):
    files_analyzed: int = Field(ge=0)
    files_skipped: int = Field(ge=0)
    findings_count: int = Field(ge=0)
    excluded_paths_count: int = Field(ge=0)
    exclusion_summary: dict[str, int] = Field(default_factory=dict)


RiskLabel = Literal["low", "medium", "high"]


class AnalysisReport(BaseModel):
    tool: Literal["code-veil-analyzer"] = "code-veil-analyzer"
    version: str = __version__
    analyzed_path: str
    summary: ReportSummary
    risk_score: int = Field(ge=0, le=100)
    risk_label: RiskLabel
    findings: list[Finding]
    ai_interpretation: dict[str, object] | None = None
