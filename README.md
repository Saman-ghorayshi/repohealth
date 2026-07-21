# repohealth

check github repo hygiene. run it against any repo and get a report on what's missing.

## install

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
