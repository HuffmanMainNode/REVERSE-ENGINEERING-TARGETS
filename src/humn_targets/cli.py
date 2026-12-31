"""Command-line interface for target record validation."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from .registry import RecordError, load_record, validate_record

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="humn-targets", description="Validate and inspect local research target records.")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, help_text in (("validate", "validate one JSON target record"), ("show", "print one target record as JSON")):
        command = commands.add_parser(name, help=help_text)
        command.add_argument("record", type=Path)
    args = parser.parse_args(argv)
    try:
        record = load_record(args.record)
        if args.command == "validate":
            errors = validate_record(record)
            if errors:
                for error in errors:
                    print(f"ERROR: {error}", file=sys.stderr)
                return 1
            print(f"VALID: {record['target_id']} — {record['name']}")
            return 0
        print(json.dumps(record, indent=2, ensure_ascii=False, sort_keys=True))
        return 0
    except RecordError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
