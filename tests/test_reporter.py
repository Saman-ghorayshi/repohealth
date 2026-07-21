from repohealth.reporter import format_report


def test_report_text_passed():
    results = [{"check": "readme", "pass": True, "message": "found README.md"}]
    report = format_report(results, "text")
    assert "1/1" in report
    assert "ok" in report


def test_report_text_failed():
    results = [{"check": "readme", "pass": False, "message": "no README"}]
    report = format_report(results, "text")
    assert "0/1" in report
    assert "x" in report
    assert "readme" in report.split("failed:")[1]


def test_report_json():
    results = [{"check": "readme", "pass": True, "message": "found it"}]
    report = format_report(results, "json")
    assert '"check"' in report
    assert '"pass": true' in report


def test_report_all_passed():
    results = [
        {"check": "readme", "pass": True, "message": "ok"},
        {"check": "license", "pass": True, "message": "ok"},
    ]
    report = format_report(results, "text")
    assert "all checks passed" in report


def test_report_mixed():
    results = [
        {"check": "readme", "pass": True, "message": "ok"},
        {"check": "license", "pass": False, "message": "missing"},
    ]
    report = format_report(results, "text")
    assert "1/2" in report
    assert "failed: license" in report
