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
