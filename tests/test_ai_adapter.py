"""OpenAI adapter tests."""

import json
from pathlib import Path

from code_veil.ai.adapter import OpenAIAdapter
from code_veil.analyzer import analyze_path

FIXTURES = Path(__file__).parent / "fixtures"


class FakeClient:
    def create_completion(self, prompt: str) -> str:
        return json.dumps(
            {
                "summary": "Deterministic signals suggest review focus areas.",
                "risk_interpretation": [
                    {
                        "signal_id": "wrapper_inflation",
                        "interpretation": "Wrapper layers may hide complexity.",
                        "confidence": "medium",
                    }
                ],
                "review_focus": ["wrappers", "managers"],
                "uncertainty_notes": ["Naming-only signals may false-positive."],
                "referenced_signal_ids": ["wrapper_inflation"],
            }
        )


def test_adapter_without_key_returns_none(monkeypatch) -> None:
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    report = analyze_path(FIXTURES / "illusion_project")
    adapter = OpenAIAdapter(client=None)
    assert adapter.interpret(report) is None


def test_adapter_with_fake_client(monkeypatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    report = analyze_path(FIXTURES / "illusion_project")
    before_score = report.risk_score
    adapter = OpenAIAdapter(client=FakeClient())
    interpretation = adapter.interpret(report)
    assert interpretation is not None
    assert report.risk_score == before_score
