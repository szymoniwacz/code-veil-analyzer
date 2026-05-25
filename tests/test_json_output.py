"""JSON output schema validation tests."""

import json
from pathlib import Path

import pytest
from jsonschema import ValidationError

from code_veil.analyzer import analyze_path
from code_veil.renderers.json import render_json
from code_veil.renderers.text import render_text
from code_veil.validation import validate_report_dict, validate_report_model

FIXTURES = Path(__file__).parent / "fixtures"
REPO_ROOT = Path(__file__).resolve().parents[1]


def test_rendered_json_validates_against_schema() -> None:
    report = analyze_path(FIXTURES / "illusion_project")
    rendered = render_json(report)
    payload = json.loads(rendered)
    validate_report_dict(payload)
    validate_report_model(report)


def test_json_includes_grouped_exclusion_summary() -> None:
    report = analyze_path(REPO_ROOT)
    payload = json.loads(render_json(report))
    summary = payload["summary"]
    assert summary["excluded_paths_count"] == len(summary["exclusion_summary"])
    assert summary["excluded_paths_count"] > 0
    assert sum(summary["exclusion_summary"].values()) == summary["files_skipped"]


def test_json_output_does_not_include_skipped_files_count() -> None:
    report = analyze_path(REPO_ROOT)
    payload = json.loads(render_json(report))
    assert "skipped_files_count" not in payload["summary"]


def test_text_output_shows_compact_exclusion_summary() -> None:
    report = analyze_path(REPO_ROOT)
    text = render_text(report)
    assert "Excluded summary:" in text
    assert "categories)" in text
    assert len(text.splitlines()) < 30


def test_invalid_payload_rejected() -> None:
    with pytest.raises(ValidationError):
        validate_report_dict({"tool": "code-veil-analyzer"})
