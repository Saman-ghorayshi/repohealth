# repohealth

<p align="left">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.11%2B-3776ab">
  <img alt="Category" src="https://img.shields.io/badge/CLI-Repo%20Hygiene%20Auditor-2ea44f">
  <img alt="Output" src="https://img.shields.io/badge/output-CLI%20%7C%20JSON-8b949e">
</p>

GitHub repository hygiene auditor CLI in Python. Checks README, license, CI workflows, contributing guide, issue templates, `.gitignore`, and changelog, emitting human-readable or JSON reports.

## Installation

```bash
pip install -e .
```

## usage

```bash
# check current directory
repohealth .

# check a specific repo
repohealth /path/to/some-repo

# json output
repohealth . --format json

# run specific checks only
repohealth . --checks readme,license,ci
```

## checks

- readme - does it have a README
- license - does it have a LICENSE
- ci - does it have github actions workflows
- contributing - does it have a CONTRIBUTING file
- issue_templates - does it have issue templates
- gitignore - does it have a .gitignore
- changelog - does it have a CHANGELOG

## run tests

```bash
pytest tests/ -v
```
