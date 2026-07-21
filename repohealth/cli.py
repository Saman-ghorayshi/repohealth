import argparse
import sys
from .checker import check_repo, CHECKS
from .reporter import format_report


def main():
    parser = argparse.ArgumentParser(prog="repohealth", description="check github repo hygiene")
    parser.add_argument("path", help="path to the repo to check (or '.' for current dir)")
    parser.add_argument("-f", "--format", choices=["text", "json"], default="text", help="output format")
    parser.add_argument("-c", "--checks", help="comma-separated list of checks to run (default: all)")
    args = parser.parse_args()

    checks = args.checks.split(",") if args.checks else None
    results = check_repo(args.path, checks=checks)
    print(format_report(results, args.format))

    failed = sum(1 for r in results if not r["pass"])
    if failed:
        sys.exit(1)
