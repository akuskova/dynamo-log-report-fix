import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_is_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    report = _load_report()
    assert isinstance(report, dict)


def test_total_requests():
    """Criterion 2: total_requests equals the number of log lines."""
    report = _load_report()
    assert report.get("total_requests") == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs."""
    report = _load_report()
    assert report.get("unique_ips") == 3


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path."""
    report = _load_report()
    assert report.get("top_path") == "/index.html"
