"""JSON output schema validation tests."""

import json
from pathlib import Path

import pytest
from jsonschema import ValidationError

from code_veil.analyzer import analyze_path
from code_veil.renderers.json import render_json
from code_veil.validation import validate_report_dict, validate_report_model

FIXTURES = Path(__file__).parent / "fixtures"


def test_rendered_json_validates_against_schema() -> None:
    report = analyze_path(FIXTURES / "illusion_project")
    rendered = render_json(report)
    payload = json.loads(rendered)
    validate_report_dict(payload)
    validate_report_model(report)


def test_invalid_payload_rejected() -> None:
    with pytest.raises(ValidationError):
        validate_report_dict({"tool": "code-veil-analyzer"})
