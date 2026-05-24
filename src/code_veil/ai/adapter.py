"""Optional OpenAI interpretation adapter."""

from __future__ import annotations

import json
import os
from typing import Protocol

from code_veil.ai.schemas import OpenAIInterpretation
from code_veil.ai.validator import validate_openai_response
from code_veil.models import AnalysisReport


class ChatClient(Protocol):
    def create_completion(self, prompt: str) -> str: ...


class OpenAIAdapter:
    def __init__(self, client: ChatClient | None = None) -> None:
        self._client = client

    def interpret(self, report: AnalysisReport) -> OpenAIInterpretation | None:
        if self._client is None and not os.getenv("OPENAI_API_KEY"):
            return None
        if self._client is None:
            return None
        prompt = _build_prompt(report)
        raw = self._client.create_completion(prompt)
        return validate_openai_response(raw)


def _build_prompt(report: AnalysisReport) -> str:
    findings = [
        {
            "category": f.category.value,
            "severity": f.severity.value,
            "message": f.message,
        }
        for f in report.findings
    ]
    return json.dumps(
        {
            "risk_score": report.risk_score,
            "risk_label": report.risk_label,
            "findings": findings,
        }
    )
