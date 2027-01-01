from humn_targets.registry import validate_record

def valid_record():
    return {
        "target_id": "T-0001", "name": "Example", "capability": "A documented capability.",
        "user_problem": "A concrete user problem.", "status": "proposed",
        "research_basis": "Public documentation.",
        "sources": [{"url": "https://example.org/spec", "access_basis": "Public documentation", "checked_on": "2026-12-31"}],
        "evidence": [{"label": "documented", "claim": "A specification exists.", "basis": "Public source"}],
        "boundaries": {"authorization_reviewed": True, "prohibited_materials_excluded": True},
    }

def test_valid_record_has_no_errors():
    assert validate_record(valid_record()) == []

def test_rejects_invalid_identifier():
    record = valid_record(); record["target_id"] = "../bad"
    assert any("target_id" in error for error in validate_record(record))

def test_rejects_unknown_status():
    record = valid_record(); record["status"] = "done-ish"
    assert any("status" in error for error in validate_record(record))

def test_rejects_local_file_source():
    record = valid_record(); record["sources"][0]["url"] = "file:///etc/passwd"
    assert any("HTTP(S)" in error for error in validate_record(record))

def test_requires_boundary_review():
    record = valid_record(); record["boundaries"]["authorization_reviewed"] = False
    assert any("authorization_reviewed" in error for error in validate_record(record))

def test_requires_evidence_basis():
    record = valid_record(); del record["evidence"][0]["basis"]
    assert any("basis" in error for error in validate_record(record))

def test_rejects_empty_source_list():
    record = valid_record(); record["sources"] = []
    assert any("non-empty array" in error for error in validate_record(record))


import json
import pytest
from humn_targets.registry import RecordError, load_record


@pytest.mark.parametrize("url", [
    "javascript:alert(1)",
    "file:///etc/passwd",
    "//example.org/path",
    "https://user:pass@example.org/private",
    "https://example.org:bad/path",
    "https:///missing-host",
    "not a url",
    " https://example.org/",
])
def test_rejects_malformed_or_unsafe_source_urls(url):
    record = valid_record()
    record["sources"][0]["url"] = url
    assert any(".url must be an absolute HTTP(S)" in error for error in validate_record(record))


@pytest.mark.parametrize("checked_on", [
    "2026-13-01", "2026-02-30", "31-12-2026", "yesterday", "", None, []
])
def test_rejects_invalid_source_calendar_dates(checked_on):
    record = valid_record()
    record["sources"][0]["checked_on"] = checked_on
    assert any(".checked_on must be a valid ISO 8601" in error for error in validate_record(record))


def test_accepts_valid_source_calendar_date():
    assert validate_record(valid_record()) == []


def test_load_record_rejects_symlink(tmp_path):
    target = tmp_path / "actual.json"
    target.write_text(json.dumps(valid_record()), encoding="utf-8")
    link = tmp_path / "linked.json"
    try:
        link.symlink_to(target)
    except (OSError, NotImplementedError):
        pytest.skip("Symlink creation is unavailable for this runner.")
    with pytest.raises(RecordError, match="symbolic link"):
        load_record(link)


def test_load_record_rejects_duplicate_json_keys(tmp_path):
    path = tmp_path / "duplicate.json"
    path.write_text('{"target_id":"T-0001","target_id":"T-0002"}', encoding="utf-8")
    with pytest.raises(RecordError, match="duplicate JSON object key"):
        load_record(path)


def test_load_record_rejects_oversized_json(tmp_path):
    from humn_targets.registry import MAX_RECORD_BYTES
    path = tmp_path / "large.json"
    path.write_bytes(b" " * (MAX_RECORD_BYTES + 1))
    with pytest.raises(RecordError, match="byte limit"):
        load_record(path)
