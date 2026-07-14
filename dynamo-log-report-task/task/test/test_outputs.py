from pathlib import Path
import json


def test_total_requests():
    """Verify total_requests count matches the log file (6 requests)."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)

    assert data["total_requests"] == 6, \
        f"Expected total_requests = 6, got {data['total_requests']}"


def test_unique_ips():
    """Verify unique_ips count matches the log file (3 unique IPs)."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)

    assert data["unique_ips"] == 3, \
        f"Expected unique_ips = 3, got {data['unique_ips']}"


def test_top_path():
    """Verify top_path is the most requested page (/index.html)."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)

    assert data["top_path"] == "/index.html", \
        f"Expected top_path = '/index.html', got '{data['top_path']}'"