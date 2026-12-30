#!/usr/bin/env python3
"""CFP-005 offline checker of normalized, synthetic-only Lab evidence.
No network or Lab execution. CHECK_OK_PENDING_REVIEW is never PASS.
"""
import argparse
import hashlib
import json
import math
import re
from pathlib import Path

IDS = ("D1", "D2", "D3", "D4", "D5", "D6")
HEX40 = re.compile(r"^[a-fA-F0-9]{40}$")
HEX64 = re.compile(r"^[a-fA-F0-9]{64}$")
UTC = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z$")

def same(a, b):
    # Python bool is a subclass of int: use exact types.
    return type(a) is type(b) and a == b

def evaluate(case, expected, actual):
    errors = []
    for key, val in expected.items():
        if key not in actual:
            errors.append("missing " + key)
        elif isinstance(val, list):
            if not any(same(actual[key], allowed) for allowed in val):
                errors.append("unexpected " + key)
        elif not same(actual[key], val):
            errors.append("unexpected " + key)
    if case == "D2":
        left = actual.get("ledger_hash_before")
        right = actual.get("ledger_hash_after")
        if not isinstance(left, str) or not HEX64.fullmatch(left) or left != right:
            errors.append("before/after ledger hash missing or differs")
    if case == "D6":
        sec = actual.get("recovery_seconds")
        if type(sec) not in (int, float) or not math.isfinite(sec) or sec < 0:
            errors.append("recovery_seconds must be finite and non-negative")
    return errors

def check_artifacts(items, root):
    if not isinstance(items, list) or not items:
        return ["missing evidence files"]
    errors = []
    for item in items:
        if not isinstance(item, dict):
            errors.append("invalid evidence item")
            continue
        name, digest = item.get("path"), item.get("sha256")
        if not isinstance(name, str) or not isinstance(digest, str) or not HEX64.fullmatch(digest):
            errors.append("invalid path or digest")
            continue
        p = (root / name).resolve()
        if Path(name).is_absolute() or not p.is_relative_to(root) or not p.is_file():
            errors.append("evidence missing/outside root")
            continue
        with p.open("rb") as f:
            sha = hashlib.sha256()
            while chunk := f.read(65536):
                sha.update(chunk)
        if sha.hexdigest().lower() != digest.lower():
            errors.append("evidence hash mismatch")
    return errors

def check_metadata(data):
    for key in ("run_id", "source_sha", "fixture_sha256", "started_utc"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError("missing metadata " + key)
    for key, pat in (("source_sha", HEX40), ("fixture_sha256", HEX64), ("started_utc", UTC)):
        if not pat.fullmatch(data[key]):
            raise ValueError("invalid metadata " + key)
    components = data.get("components")
    if not isinstance(components, list) or not components:
        raise ValueError("missing component manifest")
    for c in components:
        if not isinstance(c, dict) or any(not isinstance(c.get(k), str) or not c[k].strip()
                for k in ("name", "version", "license", "digest")):
            raise ValueError("incomplete component manifest")

def verify(expected, observed, root):
    check_metadata(observed)
    if set(expected.get("cases", {})) != set(IDS):
        raise ValueError("expected file must define exactly D1-D6")
    entries = observed.get("cases")
    if not isinstance(entries, dict) or set(entries) - set(IDS):
        raise ValueError("invalid case IDs")
    results = {}
    for case in IDS:
        entry = entries.get(case)
        if entry is None:
            results[case] = {"status": "NOT_RUN"}
            continue
        if not isinstance(entry, dict):
            raise ValueError("invalid case object")
        if entry.get("state") == "BLOCKED":
            if not isinstance(entry.get("reason"), str) or not entry["reason"].strip():
                raise ValueError("BLOCKED requires reason")
            results[case] = {"status": "BLOCKED", "reason": entry["reason"]}
            continue
        if entry.get("state") != "OBSERVED" or not isinstance(entry.get("actual"), dict):
            raise ValueError("case must have OBSERVED actual or BLOCKED reason")
        errors = evaluate(case, expected["cases"][case], entry["actual"])
        errors += check_artifacts(entry.get("evidence"), root)
        results[case] = {"status": "FAIL" if errors else "CHECK_OK_PENDING_REVIEW",
                         "errors": errors}
    return results

def self_test():
    # Pure assertion tests for checker behavior, not Lab observations.
    exp = {"event_id": "E-001", "accounting_effects_after": 1}
    h = "a" * 64
    valid = {"event_id": "E-001", "accounting_effects_after": 1,
             "ledger_hash_before": h, "ledger_hash_after": h}
    checks = [
        not evaluate("D2", exp, valid),
        bool(evaluate("D2", exp, {**valid, "accounting_effects_after": 2})),
        bool(evaluate("D2", exp, {**valid, "accounting_effects_after": True})),
        bool(evaluate("D2", exp, {**valid, "ledger_hash_after": "b" * 64})),
        not evaluate("D3", {"payment_status": ["PENDING", "REJECTED"]}, {"payment_status": "PENDING"}),
        bool(evaluate("D3", {"payment_status": ["PENDING", "REJECTED"]}, {"payment_status": "SUCCESS"})),
        not evaluate("D6", {}, {"recovery_seconds": 4.5}),
        bool(evaluate("D6", {}, {"recovery_seconds": -1})),
        bool(evaluate("D6", {}, {"recovery_seconds": float("nan")})),
        bool(check_artifacts([], Path.cwd().resolve())),
    ]
    print(json.dumps({"checker_self_test": sum(checks), "total": len(checks),
                      "lab_execution": "NOT_RUN"}))
    return 0 if all(checks) else 1

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--expected", type=Path)
    p.add_argument("--observed", type=Path)
    p.add_argument("--evidence-root", type=Path)
    args = p.parse_args()
    if args.self_test:
        return self_test()
    if not all((args.expected, args.observed, args.evidence_root)):
        p.error("expected, observed and evidence-root are required")
    try:
        expected = json.loads(args.expected.read_text(encoding="utf-8"))
        observed = json.loads(args.observed.read_text(encoding="utf-8"))
        if not isinstance(expected, dict) or not isinstance(observed, dict):
            raise ValueError("root must be an object")
        root = args.evidence_root.resolve()
        if not root.is_dir():
            raise ValueError("evidence-root must be an existing directory")
        results = verify(expected, observed, root)
        print(json.dumps({"run_id": observed["run_id"], "results": results,
                          "decision": "INDEPENDENT_REVIEW_REQUIRED"}, indent=2))
        return 0 if all(x["status"] == "CHECK_OK_PENDING_REVIEW" for x in results.values()) else 1
    except (ValueError, OSError, TypeError) as exc:
        print(json.dumps({"error": str(exc), "decision": "INVALID_INPUT"}))
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
