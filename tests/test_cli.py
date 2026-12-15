import json
from pathlib import Path

from researchtrust.cli import validate_record


ROOT = Path(__file__).resolve().parents[1]


def test_valid_record_passes(tmp_path):
    record = {
        "schema_version": "0.1.0",
        "id": "demo-001",
        "claim": "A sample computation was reproduced.",
        "status": "NUMERICALLY_VERIFIED",
        "evidence": [{"kind": "test", "description": "Example test passed."}],
        "assumptions": [],
        "limitations": ["This is not an exact proof."],
        "verification": {"method": "pytest", "outcome": "PASS"},
        "provenance": {"ai_assistance": "UNKNOWN"}
    }
    path = tmp_path / "record.json"
    path.write_text(json.dumps(record), encoding="utf-8")
    assert validate_record(path, ROOT / "schemas/evidence-record.schema.json") == []


def test_invalid_status_fails(tmp_path):
    record = {
        "schema_version": "0.1.0",
        "id": "demo-002",
        "claim": "Unverified claim.",
        "status": "CERTIFIED_TRUE",
        "evidence": [],
        "limitations": []
    }
    path = tmp_path / "record.json"
    path.write_text(json.dumps(record), encoding="utf-8")
    assert validate_record(path, ROOT / "schemas/evidence-record.schema.json")
