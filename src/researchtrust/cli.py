"""Command-line validation for ResearchTrust evidence records."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator


DEFAULT_SCHEMA = (
    Path(__file__).resolve().parents[2]
    / "schemas"
    / "evidence-record.schema.json"
)


def validate_record(record_path: Path, schema_path: Path) -> list[str]:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    record = json.loads(record_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    return [
        f"{'/'.join(map(str, error.absolute_path)) or '<root>'}: {error.message}"
        for error in sorted(validator.iter_errors(record), key=lambda e: list(map(str, e.absolute_path)))
    ]


def main() -> int:
    parser = argparse.ArgumentParser(prog="researchtrust")
    subparsers = parser.add_subparsers(dest="command", required=True)
    validate = subparsers.add_parser("validate", help="validate an evidence record")
    validate.add_argument("record", type=Path)
    validate.add_argument(
        "--schema", type=Path, default=DEFAULT_SCHEMA,
        help="path to the evidence JSON Schema",
    )
    args = parser.parse_args()

    try:
        errors = validate_record(args.record, args.schema)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1

    print(f"PASS: {args.record} conforms to {args.schema}")
    print("Note: schema validity does not establish scientific correctness.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
