"""Heuristic tests."""

from code_veil.heuristics import ALL_HEURISTICS, run_heuristics
from code_veil.models import FindingCategory
from code_veil.scanner import ScannedFile


def _file(path: str, content: str) -> ScannedFile:
    lines = content.splitlines() or [""]
    return ScannedFile(path=path, line_count=len(lines), content=content)


def test_all_heuristics_return_findings_shape() -> None:
    files = (
        _file(
            "wrappers/base_wrapper.py",
            "def wrap():\n    return inner.call()\n",
        ),
        _file("fragments/a.py", "x=1\n"),
        _file("fragments/b.py", "y=2\n"),
        _file("fragments/c.py", "z=3\n"),
        _file("fragments/d.py", "w=4\n"),
        _file("adapters/report_adapter.py", "def build_report():\n    return 1\n"),
        _file("adapters/summary_adapter.py", "def build_summary():\n    return 2\n"),
        _file(
            "managers/order_manager.py",
            "class OrderManager:\n    def run(self):\n        return self.engine.run()\n",
        ),
    )
    findings = run_heuristics(files)
    assert findings
    for finding in findings:
        assert finding.category in FindingCategory
        assert finding.evidence
        assert 0 <= finding.confidence <= 1


def test_heuristic_registry_complete() -> None:
    assert len(ALL_HEURISTICS) == 6
