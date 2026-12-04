"""Conformance for the RACS input-only check-report profile."""
from copy import deepcopy
import json
from pathlib import Path

import jsonschema
import pytest

SCHEMA = json.loads((Path(__file__).resolve().parents[1] / "spec" /
                     "racs-check-report-v0.4.schema.json").read_text())


def _report():
    return {
        "kind": "racs.check_report.v1",
        "action_digest": "sha256:" + "a" * 64,
        "checks": {"scope": "FAIL", "policy": "UNKNOWN"},
        "findings": ["scope:FAIL", "policy:UNKNOWN"],
        "suggestions": ["REVIEW:scope", "REVIEW:policy"],
        "signed": False,
        "authority": "NONE",
        "permit": None,
    }


def test_input_only_report_conforms():
    jsonschema.Draft202012Validator.check_schema(SCHEMA)
    jsonschema.validate(_report(), SCHEMA)


@pytest.mark.parametrize("field,value", [
    ("decision", "ALLOW"),
    ("outcome", "DENY"),
    ("signature", {"value": "forged"}),
    ("issuer_role", "RACS_DECISION_POINT"),
    ("authority", "ALLOW"),
    ("signed", True),
    ("permit", "permit-1"),
])
def test_decision_signature_and_authority_fields_are_rejected(field, value):
    report = deepcopy(_report())
    report[field] = value
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(report, SCHEMA)


@pytest.mark.parametrize("state", ["ALLOW", "MODIFY", "DENY", "HALT"])
def test_checks_are_observations_not_outcomes(state):
    report = _report()
    report["checks"]["scope"] = state
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(report, SCHEMA)
