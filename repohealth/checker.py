import os
from pathlib import Path


CHECKS = [
    "readme",
    "license",
    "ci",
    "contributing",
    "issue_templates",
    "gitignore",
    "changelog",
]


def check_readme(repo_path: str) -> tuple[str, bool, str]:
    for name in ["README.md", "README.rst", "README.txt", "readme.md"]:
        if os.path.exists(os.path.join(repo_path, name)):
            return ("readme", True, f"found {name}")
    return ("readme", False, "no README file found")


def check_license(repo_path: str) -> tuple[str, bool, str]:
    for name in ["LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"]:
        if os.path.exists(os.path.join(repo_path, name)):
            return ("license", True, f"found {name}")
    return ("license", False, "no LICENSE file found")


def check_ci(repo_path: str) -> tuple[str, bool, str]:
    ci_dir = os.path.join(repo_path, ".github", "workflows")
    if os.path.isdir(ci_dir):
        ymls = [f for f in os.listdir(ci_dir) if f.endswith((".yml", ".yaml"))]
        if ymls:
            return ("ci", True, f"found {len(ymls)} workflow file(s): {', '.join(ymls)}")
        return ("ci", False, ".github/workflows exists but no yaml files")
    return ("ci", False, "no .github/workflows directory")


def check_contributing(repo_path: str) -> tuple[str, bool, str]:
    for name in ["CONTRIBUTING.md", "CONTRIBUTING.rst", "contributing.md"]:
        if os.path.exists(os.path.join(repo_path, name)):
            return ("contributing", True, f"found {name}")
    return ("contributing", False, "no CONTRIBUTING file found")


def check_issue_templates(repo_path: str) -> tuple[str, bool, str]:
    templates_dir = os.path.join(repo_path, ".github", "ISSUE_TEMPLATE")
    if os.path.isdir(templates_dir):
        templates = [f for f in os.listdir(templates_dir) if f.endswith(".md")]
        if templates:
            return ("issue_templates", True, f"found {len(templates)} template(s)")
    return ("issue_templates", False, "no issue templates found")


def check_gitignore(repo_path: str) -> tuple[str, bool, str]:
    if os.path.exists(os.path.join(repo_path, ".gitignore")):
        return ("gitignore", True, "found .gitignore")
    return ("gitignore", False, "no .gitignore file")


def check_changelog(repo_path: str) -> tuple[str, bool, str]:
    for name in ["CHANGELOG.md", "CHANGELOG.rst", "CHANGES.md", "CHANGES.txt"]:
        if os.path.exists(os.path.join(repo_path, name)):
            return ("changelog", True, f"found {name}")
    return ("changelog", False, "no CHANGELOG file found")


CHECK_FNS = {
    "readme": check_readme,
    "license": check_license,
    "ci": check_ci,
    "contributing": check_contributing,
    "issue_templates": check_issue_templates,
    "gitignore": check_gitignore,
    "changelog": check_changelog,
}


def check_repo(repo_path: str, checks: list[str] | None = None) -> list[dict]:
    if checks is None:
        checks = CHECKS

    results = []
    for check_name in checks:
        if check_name not in CHECK_FNS:
            results.append({"check": check_name, "pass": False, "message": f"unknown check: {check_name}"})
            continue
        name, passed, msg = CHECK_FNS[check_name](repo_path)
        results.append({"check": name, "pass": passed, "message": msg})
    return results
