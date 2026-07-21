import tempfile
import os
import pytest
from repohealth.checker import check_repo, check_readme, check_license, check_ci
from repohealth.checker import check_contributing, check_gitignore, check_changelog
from repohealth.reporter import format_report


@pytest.fixture
def fake_repo():
    path = tempfile.mkdtemp()
    return path


def test_check_readme_found(fake_repo):
    open(os.path.join(fake_repo, "README.md"), "w").close()
    name, passed, msg = check_readme(fake_repo)
    assert passed
    assert "README.md" in msg


def test_check_readme_missing(fake_repo):
    name, passed, msg = check_readme(fake_repo)
    assert not passed
    assert "no README" in msg


def test_check_license_found(fake_repo):
    open(os.path.join(fake_repo, "LICENSE"), "w").close()
    name, passed, msg = check_license(fake_repo)
    assert passed


def test_check_license_missing(fake_repo):
    name, passed, msg = check_license(fake_repo)
    assert not passed


def test_check_ci_found(fake_repo):
    ci_dir = os.path.join(fake_repo, ".github", "workflows")
    os.makedirs(ci_dir)
    open(os.path.join(ci_dir, "ci.yml"), "w").close()
    name, passed, msg = check_ci(fake_repo)
    assert passed
    assert "ci.yml" in msg


def test_check_ci_missing(fake_repo):
    name, passed, msg = check_ci(fake_repo)
    assert not passed


def test_check_contributing_found(fake_repo):
    open(os.path.join(fake_repo, "CONTRIBUTING.md"), "w").close()
    name, passed, msg = check_contributing(fake_repo)
    assert passed


def test_check_contributing_missing(fake_repo):
    name, passed, msg = check_contributing(fake_repo)
    assert not passed


def test_check_gitignore_found(fake_repo):
    open(os.path.join(fake_repo, ".gitignore"), "w").close()
    name, passed, msg = check_gitignore(fake_repo)
    assert passed


def test_check_gitignore_missing(fake_repo):
    name, passed, msg = check_gitignore(fake_repo)
    assert not passed


def test_check_changelog_found(fake_repo):
    open(os.path.join(fake_repo, "CHANGELOG.md"), "w").close()
    name, passed, msg = check_changelog(fake_repo)
    assert passed


def test_check_changelog_missing(fake_repo):
    name, passed, msg = check_changelog(fake_repo)
    assert not passed


def test_check_repo_all(fake_repo):
    open(os.path.join(fake_repo, "README.md"), "w").close()
    open(os.path.join(fake_repo, "LICENSE"), "w").close()
    open(os.path.join(fake_repo, ".gitignore"), "w").close()

    results = check_repo(fake_repo)
    assert len(results) == 7
    readme_result = [r for r in results if r["check"] == "readme"][0]
    assert readme_result["pass"]
    ci_result = [r for r in results if r["check"] == "ci"][0]
    assert not ci_result["pass"]


def test_check_repo_specific_checks(fake_repo):
    open(os.path.join(fake_repo, "README.md"), "w").close()
    results = check_repo(fake_repo, checks=["readme", "license"])
    assert len(results) == 2


def test_check_repo_unknown_check(fake_repo):
    results = check_repo(fake_repo, checks=["nonexistent"])
    assert results[0]["pass"] is False
    assert "unknown" in results[0]["message"]


def test_format_report_text(fake_repo):
    open(os.path.join(fake_repo, "README.md"), "w").close()
    results = check_repo(fake_repo, checks=["readme", "license"])
    report = format_report(results, "text")
    assert "repo health" in report
    assert "ok" in report
    assert "x" in report


def test_format_report_json(fake_repo):
    open(os.path.join(fake_repo, "README.md"), "w").close()
    results = check_repo(fake_repo, checks=["readme"])
    report = format_report(results, "json")
    assert '"check": "readme"' in report
    assert '"pass": true' in report


def test_format_report_all_passed(fake_repo):
    open(os.path.join(fake_repo, "README.md"), "w").close()
    open(os.path.join(fake_repo, "LICENSE"), "w").close()
    open(os.path.join(fake_repo, ".gitignore"), "w").close()
    ci_dir = os.path.join(fake_repo, ".github", "workflows")
    os.makedirs(ci_dir)
    open(os.path.join(ci_dir, "ci.yml"), "w").close()
    open(os.path.join(fake_repo, "CONTRIBUTING.md"), "w").close()
    open(os.path.join(fake_repo, "CHANGELOG.md"), "w").close()
    templates_dir = os.path.join(fake_repo, ".github", "ISSUE_TEMPLATE")
    os.makedirs(templates_dir)
    open(os.path.join(templates_dir, "bug.md"), "w").close()

    results = check_repo(fake_repo)
    report = format_report(results, "text")
    assert "all checks passed" in report
