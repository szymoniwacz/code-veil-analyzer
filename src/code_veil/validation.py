"""JSON schema validation for analysis reports."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

import jsonschema
from jsonschema import Draft202012Validator

from code_veil.models import AnalysisReport

SCHEMA_PATH = Path(__file__).resolve().parents[2] / "schemas" / "analysis-report.schema.json"


@lru_cache(maxsize=1)
def _validator() -> Draft202012Validator:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    return Draft202012Validator(schema)


def validate_report_dict(payload: dict[str, object]) -> None:
    _validator().validate(payload)


def validate_report_model(report: AnalysisReport) -> None:
    validate_report_dict(report.model_dump(mode="json", exclude_none=True))
