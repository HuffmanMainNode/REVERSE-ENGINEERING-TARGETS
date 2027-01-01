"""Validation and loading for target research records."""
from __future__ import annotations
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from typing import Any

STATUSES = {"proposed", "assessing", "researching", "building", "validating", "released", "paused", "closed"}
EVIDENCE_LABELS = {"verified", "documented", "hypothesis", "blocked"}
TARGET_ID = re.compile(r"^T-[0-9]{4,}$")
MAX_RECORD_BYTES = 1_048_576
REQUIRED = {"target_id", "name", "capability", "user_problem", "status", "research_basis", "sources", "evidence"}

class RecordError(ValueError):
    """Raised when a target record cannot be read or parsed."""

def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise RecordError(f"duplicate JSON object key: {key!r}")
        result[key] = value
    return result


def load_record(path: str | Path) -> dict[str, Any]:
    record_path = Path(path)
    if record_path.is_symlink():
        raise RecordError("refusing to read a symbolic link record")
    try:
        if not record_path.is_file():
            raise RecordError("record path must be a regular file")
        with record_path.open("rb") as stream:
            raw = stream.read(MAX_RECORD_BYTES + 1)
    except RecordError:
        raise
    except OSError as exc:
        raise RecordError(f"cannot read record: {exc}") from exc
    if len(raw) > MAX_RECORD_BYTES:
        raise RecordError(f"record exceeds {MAX_RECORD_BYTES} byte limit")
    try:
        text = raw.decode("utf-8", errors="strict")
        value = json.loads(text, object_pairs_hook=_unique_object)
    except UnicodeError as exc:
        raise RecordError("record must be valid UTF-8") from exc
    except json.JSONDecodeError as exc:
        raise RecordError(f"invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}") from exc
    if not isinstance(value, dict):
        raise RecordError("record root must be a JSON object")
    return value

def _valid_http_url(value: Any) -> bool:
    if not isinstance(value, str) or not value or value != value.strip():
        return False
    try:
        parsed = urlsplit(value)
        # Accessing port also validates malformed port syntax.
        _ = parsed.port
        return (
            parsed.scheme in {"http", "https"}
            and bool(parsed.hostname)
            and not parsed.username
            and not parsed.password
            and not any(character.isspace() for character in value)
        )
    except ValueError:
        return False


def _valid_calendar_date(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def validate_record(record: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    missing = sorted(REQUIRED - record.keys())
    if missing:
        return ["missing required fields: " + ", ".join(missing)]
    for field in ("name", "capability", "user_problem", "research_basis"):
        if not isinstance(record.get(field), str) or not record[field].strip():
            errors.append(f"{field} must be a non-empty string")
    if not isinstance(record.get("target_id"), str) or not TARGET_ID.fullmatch(record["target_id"]):
        errors.append("target_id must match T- followed by at least four digits")
    if record.get("status") not in STATUSES:
        errors.append("status must be one of: " + ", ".join(sorted(STATUSES)))
    sources = record.get("sources")
    if not isinstance(sources, list) or not sources:
        errors.append("sources must be a non-empty array")
    else:
        for i, source in enumerate(sources):
            if not isinstance(source, dict):
                errors.append(f"sources[{i}] must be an object")
                continue
            if not _valid_http_url(source.get("url")):
                errors.append(f"sources[{i}].url must be an absolute HTTP(S) URL without embedded credentials")
            if not _valid_calendar_date(source.get("checked_on")):
                errors.append(f"sources[{i}].checked_on must be a valid ISO 8601 calendar date (YYYY-MM-DD)")
            if not isinstance(source.get("access_basis"), str) or not source["access_basis"].strip():
                errors.append(f"sources[{i}].access_basis must be a non-empty string")
    evidence = record.get("evidence")
    if not isinstance(evidence, list):
        errors.append("evidence must be an array")
    else:
        for i, item in enumerate(evidence):
            if not isinstance(item, dict):
                errors.append(f"evidence[{i}] must be an object")
                continue
            if item.get("label") not in EVIDENCE_LABELS:
                errors.append(f"evidence[{i}].label must be one of: " + ", ".join(sorted(EVIDENCE_LABELS)))
            for field in ("claim", "basis"):
                if not isinstance(item.get(field), str) or not item[field].strip():
                    errors.append(f"evidence[{i}].{field} must be a non-empty string")
    boundaries = record.get("boundaries", {})
    if not isinstance(boundaries, dict):
        errors.append("boundaries must be an object")
    else:
        if boundaries.get("authorization_reviewed") is not True:
            errors.append("boundaries.authorization_reviewed must be true")
        if boundaries.get("prohibited_materials_excluded") is not True:
            errors.append("boundaries.prohibited_materials_excluded must be true")
    return errors

def validate_file(path: str | Path) -> list[str]:
    try:
        return validate_record(load_record(path))
    except RecordError as exc:
        return [str(exc)]
