"""Analyzer integration tests."""

import json
from pathlib import Path

from code_veil.analyzer import analyze_path
from code_veil.renderers.json import render_json
from code_veil.validation import validate_report_dict

FIXTURES = Path(__file__).parent / "fixtures"


def test_clean_project_low_risk() -> None:
    report = analyze_path(FIXTURES / "clean_project")
    assert report.risk_label == "low"
    assert report.risk_score <= 29


def test_illusion_project_elevated_risk() -> None:
    report = analyze_path(FIXTURES / "illusion_project")
    assert report.risk_label in {"medium", "high"}
    assert report.findings
    payload = json.loads(render_json(report))
    validate_report_dict(payload)
