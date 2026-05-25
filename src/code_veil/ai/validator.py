"""OpenAI response validation."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from jsonschema import Draft202012Validator

from code_veil.ai.schemas import OpenAIInterpretation

SCHEMA_PATH = Path(__file__).resolve().parents[3] / "schemas" / "openai-response.schema.json"


@lru_cache(maxsize=1)
def _validator() -> Draft202012Validator:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    return Draft202012Validator(schema)


def validate_openai_response(raw: str) -> OpenAIInterpretation:
    payload = json.loads(raw)
    _validator().validate(payload)
    return OpenAIInterpretation.model_validate(payload)
