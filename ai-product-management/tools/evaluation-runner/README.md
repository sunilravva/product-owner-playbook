# Deterministic AI Output Evaluation Runner

A small, dependency-free Python starter tool for Product Managers and engineering teams who want repeatable deterministic checks over recorded AI outputs.

It helps validate explicit requirements such as:
- Required phrases or fields are present.
- Prohibited phrases do not appear.
- A structured JSON response is valid and contains required keys.
- Output length stays within a defined bound.
- Each evaluation case has a corresponding captured output.

It does **not** call a model or assess semantic quality, factuality, fairness, safety, user value or regulatory compliance. It is one layer of a broader evaluation system.

## Requirements

- Python 3.9 or later.
- No third-party packages.

## Run the sample

From this folder:

```bash
python eval_runner.py --cases examples/eval-cases.jsonl --outputs examples/eval-outputs.jsonl --report report.json
```

Exit codes:
- `0`: all deterministic checks passed.
- `1`: one or more checks failed or outputs were missing.
- `2`: invalid input, unsupported check or file error.

The sample files are synthetic teaching examples only.

## Input format

Each line in the cases file is a JSON object:

```json
{
  "case_id": "CASE-001",
  "criticality": "high",
  "checks": [
    {"type": "contains_all", "values": ["source", "case reference"]},
    {"type": "not_contains", "values": ["guaranteed"]}
  ]
}
```

Each line in the outputs file is a JSON object:

```json
{
  "case_id": "CASE-001",
  "output": "Captured response text from your AI application."
}
```

Case IDs must be unique and must match between files. Output order does not matter.

## Supported deterministic checks

| Check | Configuration | Meaning |
|---|---|---|
| `contains_all` | `values: [strings]` | Every listed string must appear (case-insensitive) |
| `contains_any` | `values: [strings]` | At least one listed string must appear |
| `not_contains` | `values: [strings]` | None of the listed strings may appear |
| `equals` | `value: string` | Exact trimmed text match |
| `json_valid` | no extra fields | Output must parse as JSON |
| `json_keys` | `keys: [strings]` | JSON output must be an object with all required keys |
| `min_chars` | `value: integer` | Output must meet minimum length |
| `max_chars` | `value: integer` | Output must not exceed maximum length |

## Recommended use in an AI product evaluation process

1. Create representative and permitted evaluation cases.
2. Capture outputs with model, prompt, retrieval, tool and configuration versions.
3. Run these deterministic checks.
4. Review failures and traces.
5. Use task-specific rubrics and human expert review for meaning, correctness and usefulness.
6. Add critical failures to regression tests.
7. Re-run after material model, prompt, data, retrieval or tool changes.

## Important limitations

- Keyword presence does not prove that a statement is correct or properly grounded.
- A valid JSON object does not prove that its values are correct.
- A passing run does not establish that a product is safe or production-ready.
- The `criticality` field is reported to help triage; the runner does not define your risk appetite or replace release governance.
- Do not include sensitive personal data, secrets or confidential production data in sample files.
