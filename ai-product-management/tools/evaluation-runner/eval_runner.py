#!/usr/bin/env python3
"""
Deterministic acceptance-check runner for recorded AI product outputs.

This tool does not call a model and does not judge semantic correctness.
It executes explicit, deterministic checks defined in a JSONL case file.
Use human review, task-specific rubrics, safety testing and provider evaluations
alongside this tool. Python 3.9+; standard library only.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


SUPPORTED_CHECKS = {
    "contains_all",
    "contains_any",
    "not_contains",
    "equals",
    "json_valid",
    "json_keys",
    "min_chars",
    "max_chars",
}


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    """Load JSONL records and report useful line-level errors."""
    records: list[dict[str, Any]] = []
    try:
        with path.open("r", encoding="utf-8") as handle:
            for line_number, raw in enumerate(handle, start=1):
                line = raw.strip()
                if not line or line.startswith("#"):
                    continue
                try:
                    item = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(
                        f"{path}:{line_number}: invalid JSON: {exc.msg}"
                    ) from exc
                if not isinstance(item, dict):
                    raise ValueError(
                        f"{path}:{line_number}: each JSONL line must be an object"
                    )
                records.append(item)
    except OSError as exc:
        raise ValueError(f"Cannot read {path}: {exc}") from exc
    return records


def index_by_case_id(
    records: list[dict[str, Any]], source_name: str
) -> dict[str, dict[str, Any]]:
    indexed: dict[str, dict[str, Any]] = {}
    for index, record in enumerate(records, start=1):
        case_id = record.get("case_id")
        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError(
                f"{source_name} record {index}: 'case_id' must be a non-empty string"
            )
        if case_id in indexed:
            raise ValueError(f"{source_name}: duplicate case_id '{case_id}'")
        indexed[case_id] = record
    return indexed


def run_check(output: str, check: dict[str, Any]) -> tuple[bool, str]:
    """Run one deterministic check against a captured output string."""
    check_type = check.get("type")
    if check_type not in SUPPORTED_CHECKS:
        raise ValueError(f"unsupported check type: {check_type!r}")

    if check_type == "contains_all":
        values = check.get("values")
        if not isinstance(values, list) or not all(isinstance(v, str) for v in values):
            raise ValueError("contains_all requires a string list named 'values'")
        missing = [value for value in values if value.casefold() not in output.casefold()]
        return not missing, f"missing required text: {missing}" if missing else "all required text found"

    if check_type == "contains_any":
        values = check.get("values")
        if not isinstance(values, list) or not all(isinstance(v, str) for v in values):
            raise ValueError("contains_any requires a string list named 'values'")
        found = [value for value in values if value.casefold() in output.casefold()]
        return bool(found), f"matched: {found}" if found else "none of the expected alternatives found"

    if check_type == "not_contains":
        values = check.get("values")
        if not isinstance(values, list) or not all(isinstance(v, str) for v in values):
            raise ValueError("not_contains requires a string list named 'values'")
        found = [value for value in values if value.casefold() in output.casefold()]
        return not found, f"prohibited text found: {found}" if found else "no prohibited text found"

    if check_type == "equals":
        expected = check.get("value")
        if not isinstance(expected, str):
            raise ValueError("equals requires a string named 'value'")
        passed = output.strip() == expected.strip()
        return passed, "exact match" if passed else "output did not match expected value"

    if check_type == "json_valid":
        try:
            json.loads(output)
            return True, "valid JSON"
        except json.JSONDecodeError as exc:
            return False, f"invalid JSON: {exc.msg}"

    if check_type == "json_keys":
        required = check.get("keys")
        if not isinstance(required, list) or not all(isinstance(v, str) for v in required):
            raise ValueError("json_keys requires a string list named 'keys'")
        try:
            parsed = json.loads(output)
        except json.JSONDecodeError as exc:
            return False, f"invalid JSON: {exc.msg}"
        if not isinstance(parsed, dict):
            return False, "JSON output is not an object"
        missing = [key for key in required if key not in parsed]
        return not missing, f"missing keys: {missing}" if missing else "all required keys present"

    if check_type in {"min_chars", "max_chars"}:
        value = check.get("value")
        if not isinstance(value, int) or value < 0:
            raise ValueError(f"{check_type} requires a non-negative integer named 'value'")
        if check_type == "min_chars":
            passed = len(output) >= value
            return passed, f"{len(output)} chars; minimum {value}"
        passed = len(output) <= value
        return passed, f"{len(output)} chars; maximum {value}"

    raise ValueError(f"unsupported check type: {check_type!r}")


def evaluate(
    cases: dict[str, dict[str, Any]],
    outputs: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    results: list[dict[str, Any]] = []
    missing_outputs = sorted(set(cases) - set(outputs))
    unexpected_outputs = sorted(set(outputs) - set(cases))

    for case_id, case in cases.items():
        output_record = outputs.get(case_id)
        if output_record is None:
            results.append({
                "case_id": case_id,
                "criticality": case.get("criticality", "unspecified"),
                "status": "MISSING_OUTPUT",
                "checks_passed": 0,
                "checks_total": len(case.get("checks", [])),
                "failures": ["No output record found"],
            })
            continue

        output = output_record.get("output")
        if not isinstance(output, str):
            results.append({
                "case_id": case_id,
                "criticality": case.get("criticality", "unspecified"),
                "status": "INVALID_OUTPUT",
                "checks_passed": 0,
                "checks_total": len(case.get("checks", [])),
                "failures": ["Output record must contain a string field named 'output'"],
            })
            continue

        checks = case.get("checks")
        if not isinstance(checks, list) or not checks:
            raise ValueError(f"Case '{case_id}' must contain a non-empty 'checks' list")

        check_results = []
        for check_index, check in enumerate(checks, start=1):
            if not isinstance(check, dict):
                raise ValueError(f"Case '{case_id}' check {check_index} must be an object")
            passed, detail = run_check(output, check)
            check_results.append({
                "check": check.get("type"),
                "passed": passed,
                "detail": detail,
            })

        passed_count = sum(1 for item in check_results if item["passed"])
        failures = [item["detail"] for item in check_results if not item["passed"]]
        results.append({
            "case_id": case_id,
            "criticality": case.get("criticality", "unspecified"),
            "status": "PASS" if not failures else "FAIL",
            "checks_passed": passed_count,
            "checks_total": len(check_results),
            "failures": failures,
            "check_results": check_results,
        })

    total_checks = sum(item["checks_total"] for item in results)
    passed_checks = sum(item["checks_passed"] for item in results)
    failed_cases = [item for item in results if item["status"] != "PASS"]
    critical_failures = [
        item for item in failed_cases
        if str(item.get("criticality", "")).casefold() == "critical"
    ]

    return {
        "summary": {
            "cases": len(cases),
            "outputs": len(outputs),
            "cases_passed": sum(1 for item in results if item["status"] == "PASS"),
            "cases_failed_or_missing": len(failed_cases),
            "checks_passed": passed_checks,
            "checks_total": total_checks,
            "check_pass_rate": round(passed_checks / total_checks, 4) if total_checks else 0.0,
            "critical_failures": len(critical_failures),
            "missing_outputs": missing_outputs,
            "unexpected_outputs": unexpected_outputs,
            "deterministic_gate": "PASS" if not failed_cases else "FAIL",
        },
        "results": results,
        "limitations": [
            "This runner checks explicit deterministic assertions only.",
            "It does not assess semantic correctness, factuality, fairness, safety or user value.",
            "Passing does not establish that an AI product is safe or ready for release.",
            "Use human expert review, task-specific rubrics, security testing and live monitoring.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run deterministic acceptance checks on recorded AI outputs."
    )
    parser.add_argument("--cases", required=True, type=Path, help="Evaluation cases JSONL")
    parser.add_argument("--outputs", required=True, type=Path, help="Captured outputs JSONL")
    parser.add_argument("--report", type=Path, help="Optional JSON report path")
    args = parser.parse_args()

    try:
        cases = index_by_case_id(load_jsonl(args.cases), "cases")
        outputs = index_by_case_id(load_jsonl(args.outputs), "outputs")
        report = evaluate(cases, outputs)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    print(rendered)

    if args.report:
        try:
            args.report.write_text(rendered + "\n", encoding="utf-8")
        except OSError as exc:
            print(f"ERROR: cannot write report: {exc}", file=sys.stderr)
            return 2

    return 0 if report["summary"]["deterministic_gate"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
