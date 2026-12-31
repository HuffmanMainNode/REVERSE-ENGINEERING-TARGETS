"""Validation and loading for target research records."""
from __future__ import annotations
import json
import re
from pathlib import Path
from typing import Any

STATUSES = {"proposed", "assessing", "researching", "building", "validating", "released", "paused", "closed"}
EVIDENCE_LABELS = {"verified", "documented", "hypothesis", "blocked"}
TARGET_ID = re.compile(r"^T-[0-9]{4,}$")
REQUIRED = {"target_id", "name", "capability", "user_problem", "status", "research_basis", "sources", "evidence"}

class RecordError(ValueError):
    """Raised when a target record cannot be read or parsed."""

def load_record(path: str | Path) -> dict[str, Any]:
    try:
        raw = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise RecordError(f"cannot read record: {exc}") from exc
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RecordError(f"invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}") from exc
    if not isinstance(value, dict):
        raise RecordError("record root must be a JSON object")
    return value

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
            if not isinstance(source.get("url"), str) or not source["url"].startswith(("https://", "http://")):
                errors.append(f"sources[{i}].url must be an HTTP(S) URL")
            for field in ("access_basis", "checked_on"):
                if not isinstance(source.get(field), str) or not source[field].strip():
                    errors.append(f"sources[{i}].{field} must be a non-empty string")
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
