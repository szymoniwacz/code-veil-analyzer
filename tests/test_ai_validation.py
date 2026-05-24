"""OpenAI response validation tests."""

import json

import pytest
from jsonschema import ValidationError

from code_veil.ai.validator import validate_openai_response

VALID = {
    "summary": "Signals warrant review.",
    "risk_interpretation": [
        {
            "signal_id": "fake_modularity",
            "interpretation": "Modules may be thin.",
            "confidence": "medium",
        }
    ],
    "review_focus": ["managers"],
    "uncertainty_notes": ["Heuristic only."],
    "referenced_signal_ids": ["fake_modularity"],
}


def test_valid_openai_response() -> None:
    result = validate_openai_response(json.dumps(VALID))
    assert result.summary == "Signals warrant review."


def test_invalid_openai_response_rejected() -> None:
    with pytest.raises(ValidationError):
        validate_openai_response(json.dumps({"summary": "missing fields"}))
