#!/usr/bin/env python3
"""Run the whole verification set with correct arguments and exit codes.

  python tools/verify_all.py              every step
  python tools/verify_all.py --list       step names
  python tools/verify_all.py --only build articles axioms

Each step prints its own output; the exit code is 1 if any step failed.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def lake() -> str:
    found = shutil.which("lake")
    if found:
        return found
    for name in ("lake.exe", "lake"):
        candidate = Path.home() / ".elan" / "bin" / name
        if candidate.exists():
            return str(candidate)
    return "lake"


def steps() -> list[tuple[str, list[str]]]:
    py = sys.executable
    return [
        ("build", [lake(), "build"]),
        ("catalogue", [py, "tools/catalogue.py", "--check"]),
        ("charter", [py, "tools/charter.py", "--check"]),
        ("charter-links", [py, "tools/charter_links.py", "--check"]),
        ("cross-references", [py, "tools/cross_references.py", "--check"]),
        ("opendata", [py, "tools/opendata.py", "--check"]),
        ("articles", [py, "tools/articles.py", "--check"]),
        ("axioms", [py, "tools/axioms.py", "--check"]),
        ("charts", [py, "tools/chart_qa.py"]),
        ("tests", [py, "-m", "unittest", "discover", "-s", "tools", "-p", "test_*.py"]),
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="print step names")
    parser.add_argument("--only", nargs="+", metavar="NAME", help="run named steps")
    args = parser.parse_args()
    selected = steps()
    if args.only:
        wanted = set(args.only)
        selected = [(name, command) for name, command in selected if name in wanted]
        unknown = wanted - {name for name, _ in selected}
        if unknown:
            print(f"unknown step(s): {sorted(unknown)}", file=sys.stderr)
            return 2
    if args.list:
        print("\n".join(name for name, _ in selected))
        return 0
    failures: list[str] = []
    for name, command in selected:
        print(f"\n=== {name} ===", flush=True)
        if subprocess.run(command, cwd=ROOT).returncode != 0:
            failures.append(name)
    print(f"\n{len(selected) - len(failures)}/{len(selected)} steps passed")
    if failures:
        print("FAILED: " + ", ".join(failures))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
