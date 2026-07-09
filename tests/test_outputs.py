import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
ACCESS_LOG_PATH = Path("/app/access.log")


def _expected_stats() -> dict[str, int | str]:
    import re
    from collections import Counter

    paths: Counter[str] = Counter()
    ips: set[str] = set()
    total = 0

    for line in ACCESS_LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1

    top_path = sorted(paths.items(), key=lambda item: (-item[1], item[0]))[0][0]
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": top_path,
    }


def test_report_schema() -> None:
    """Criterion 1: report exists with required JSON keys."""
    assert REPORT_PATH.exists(), "report.json not found"
    data = json.loads(REPORT_PATH.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests() -> None:
    """Criterion 2: total_requests matches non-empty log lines."""
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected_stats()
    assert data["total_requests"] == expected["total_requests"]


def test_unique_ips() -> None:
    """Criterion 3: unique_ips matches distinct client IPs."""
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected_stats()
    assert data["unique_ips"] == expected["unique_ips"]


def test_top_path() -> None:
    """Criterion 4: top_path is the most frequent path (lexicographic tie-break)."""
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected_stats()
    assert data["top_path"] == expected["top_path"]
