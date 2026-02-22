# Results

This folder contains numerical results from:

> **"Context-Aware Security Telemetry Reduction: A Streaming Architecture for Scalable SOC Pipelines"**  
> IEEE Access, 2026

All results are from **n=3 independent runs** with a 30-second warm-up discard, at a fixed replay rate of **5,000 EPS** on an Ubuntu 22.04 server (Xeon Silver 4310, 64 GB RAM, NVMe SSD).

---

## Files

| File | Paper Table | Description |
|------|-------------|-------------|
| `table3_reduction_coverage.csv` | Table III | All 5 profiles × 2 datasets — Reduction, Throughput, Coverage, Latency p95 |
| `table4_baseline_comparison.csv` | Table IV | Proposed architecture vs Filebeat baseline at 5k EPS |
| `table5_statistical_tests.csv` | Table V | Paired t-test p-values + Cohen's d (Template Hashing vs Sampling) |

---

## How to reproduce

Run all 6 profiles using `scripts/replay.py` against your local copy of CIC-IDS2017 or UNSW-NB15:

```bash
for profile in baseline filter prune sample template-hash combined; do
  python scripts/replay.py \
    --input data/cicids_sample.csv \
    --format csv \
    --profile $profile
done
```

Then query metrics from ClickHouse as described in [docs/metrics.md](../docs/metrics.md).

---

## Significance legend (Table V)

| Symbol | Meaning |
|--------|---------|
| `*` | p < 0.05 |
| `**` | p < 0.01 |
| `***` | p < 0.001 |

Cohen's d thresholds: small < 0.5, medium 0.5–0.8, **large > 0.8** (all results in paper exceed large threshold)
