---
name: run-eval
description: Run the eval harness against a model checkpoint and record quality, latency, cost, and throughput metrics.
allowed-tools: Read, Grep, Glob, Bash
---

# Run eval

Run the eval harness against the current model and record results.

## Steps

1. Read `src/evals/` to understand what metrics are collected.
2. Run `make eval` and capture output to `.factory/runs/eval-<timestamp>.log`.
3. Parse results: ROUGE-L, BERTScore F1, P95 latency (ms), cost per 1K calls ($), throughput (req/s).
4. Compare against the last run (`.factory/runs/eval-latest.log`) and report the delta.
5. Write a summary table to stdout.
6. If any metric regressed more than 5% from the baseline, flag it as a regression.

## Output format

```
Eval results — <model> on <dataset> — <timestamp>
─────────────────────────────────────────────────
Metric            Value     vs baseline    Status
─────────────────────────────────────────────────
ROUGE-L           0.412     +0.021         ✓
BERTScore F1      0.871     -0.003         ✓
P95 latency (ms)  312       -18            ✓
Cost / 1K calls   $0.042    -$0.008        ✓
Throughput        48 req/s  +6             ✓
─────────────────────────────────────────────────
```
