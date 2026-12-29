# Sample evaluation data

The JSONL files in this folder are fictional examples for trying the deterministic evaluation runner.

- `eval-cases.jsonl`: explicit deterministic checks and criticality labels.
- `eval-outputs.jsonl`: sample captured output records.

Run from the `evaluation-runner` folder:

```bash
python eval_runner.py --cases examples/eval-cases.jsonl --outputs examples/eval-outputs.jsonl
```

The checks demonstrate basic string and JSON contract assertions only. They do not prove semantic correctness, factuality, fairness, safety or release readiness.
