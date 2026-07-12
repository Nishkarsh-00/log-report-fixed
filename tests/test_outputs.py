import json
from pathlib import Path

REPORT = Path("/app/report.json")

EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_exists():
    """Success Criterion 5: The report is saved to /app/report.json."""
    assert REPORT.exists(), "report.json was not created"


def test_report_contents():
    """Success Criteria 1-4: The report contains the expected JSON values."""
    data = json.loads(REPORT.read_text())
    assert data == EXPECTED