"""OpenAI interpretation models."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel


class RiskInterpretationItem(BaseModel):
    signal_id: str
    interpretation: str
    confidence: Literal["low", "medium", "high"]


class OpenAIInterpretation(BaseModel):
    summary: str
    risk_interpretation: list[RiskInterpretationItem]
    review_focus: list[str]
    uncertainty_notes: list[str]
    referenced_signal_ids: list[str]
