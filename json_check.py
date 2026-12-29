"""Check UTF-8 JSON files without changing them."""

import argparse
import json
import sys
from pathlib import Path


def reject_constant(value):
    raise ValueError(f"Invalid JSON constant {value}")


def check(path):
    try:
        with path.open(encoding="utf-8") as stream:
            json.load(stream, parse_constant=reject_constant, parse_int=str)
    except json.JSONDecodeError as error:
        return f"{error.msg} at line {error.lineno}, column {error.colno}"
    except (OSError, ValueError, RecursionError) as error:
        return str(error)
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="Files or directories")
    args = parser.parse_args(argv)
    files = set()
    for path in args.paths:
        if path.is_dir():
            files.update(p for p in path.rglob("*.json") if p.is_file())
        else:
            files.add(path)
    if not files:
        print("No JSON files found", file=sys.stderr)
        return 2
    failed = 0
    for path in sorted(files):
        error = check(path)
        if error:
            failed += 1
            print(f"FAIL {path} — {error}", file=sys.stderr)
        else:
            print(f"OK   {path}")
    print(f"{len(files)} checked, {failed} failed")
    return int(failed > 0)


if __name__ == "__main__":
    sys.exit(main())
