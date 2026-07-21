import json


def format_report(results: list[dict], fmt: str = "text") -> str:
    if fmt == "json":
        return json.dumps(results, indent=2)

    lines = []
    passed = sum(1 for r in results if r["pass"])
    total = len(results)
    lines.append(f"repo health: {passed}/{total} checks passed")
    lines.append("")
    for r in results:
        status = "PASS" if r["pass"] else "FAIL"
        icon = "ok" if r["pass"] else "x"
        lines.append(f"  [{icon}] {r['check']:20} {status:4}  {r['message']}")
    lines.append("")
    if passed == total:
        lines.append("all checks passed, nice")
    else:
        failed = [r["check"] for r in results if not r["pass"]]
        lines.append(f"failed: {', '.join(failed)}")
    return "\n".join(lines)
