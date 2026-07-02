import json
from pathlib import Path


REPORT_PATH = "/app/report.json"


def _load_report():
    return json.loads(Path(REPORT_PATH).read_text())


def test_report_exists():
    # criterion 1 - /app/report.json must exist and contain valid JSON
    assert Path(REPORT_PATH).exists(), f"expected report at {REPORT_PATH}"


def test_total_requests():
    # criterion 2 - total number of log entries
    report = _load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    # criterion 3 - number of distinct client IP addresses
    report = _load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    # criterion 4 - the URL path that appears most often
    report = _load_report()
    assert report["top_path"] == "/index.html"
