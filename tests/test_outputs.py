import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_schema():
    """Criterion 1: /app/report.json exists and has exactly the required JSON keys."""
    data = load_report()
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert set(data) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(data["total_requests"], int)
    assert isinstance(data["unique_ips"], int)
    assert isinstance(data["top_path"], str)


def test_total_requests():
    """Criterion 2: total_requests counts every non-empty access log line."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips counts distinct client IP addresses."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path."""
    assert load_report()["top_path"] == "/index.html"
