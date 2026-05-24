"""JSON report renderer."""

from __future__ import annotations

import json

from code_veil.models import AnalysisReport


def render_json(report: AnalysisReport) -> str:
    payload = report.model_dump(mode="json", exclude_none=True)
    return json.dumps(payload, indent=2, sort_keys=True) + "\n"
