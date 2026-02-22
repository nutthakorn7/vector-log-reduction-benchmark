# Evaluation Metrics

This document defines the four metrics used in the paper:

> **"Context-Aware Security Telemetry Reduction: A Streaming Architecture for Scalable SOC Pipelines"**  
> IEEE Access, 2026

---

## 1. Throughput (kEPS)

**Definition:** Events processed per second at the Vector output sink, measured in thousands.

```sql
-- Measured externally via Python replay timer
throughput_keps = total_events_output / elapsed_seconds / 1000
```

**Paper result:** Template Hashing: 5.8 kEPS, Sampling: 7.4 kEPS, Filebeat baseline: 4.0 kEPS

---

## 2. Byte Reduction (%)

**Definition:** Percentage reduction in total payload bytes from source to sink.

```
byte_reduction = (1 - output_bytes / input_bytes) × 100
```

**ClickHouse query:**
```sql
SELECT
  profile,
  (1 - sum(length(message)) / any(input_total_bytes)) * 100 AS byte_reduction_pct
FROM logs.reduced
GROUP BY profile
ORDER BY byte_reduction_pct DESC;
```

**Paper result:** Template Hashing: 68%, Sampling: 90%, Combined/Hybrid: 90.5%

---

## 3. Attack Coverage (%)

**Definition:** Fraction of originally-attack-labeled events retained after reduction.

```
attack_coverage = retained_attack_events / total_input_attack_events × 100
```

**ClickHouse query:**
```sql
SELECT
  profile,
  sum(if(is_attack = 1, 1, 0)) AS retained_attacks,
  (retained_attacks / (SELECT count() FROM logs.raw WHERE is_attack=1)) * 100 AS coverage_pct
FROM logs.reduced
GROUP BY profile;
```

**Paper result:** Template Hashing: >99%, Sampling: ~98%, Field Pruning: 99.5%

---

## 4. Latency p95 (ms)

**Definition:** 95th-percentile end-to-end event traversal time from replay emission to ClickHouse insertion.

```python
# Measured in replay.py via timestamp delta
latency_ms = t_clickhouse_insert - t_source_emit
p95 = np.percentile(latency_ms_list, 95)
```

**Paper result:** All profiles < 12ms p95 at 5,000 EPS

---

## Experimental Conditions

| Parameter | Value |
|-----------|-------|
| Hardware | Xeon Silver 4310, 64 GB RAM, NVMe SSD |
| OS | Ubuntu 22.04 |
| Vector | v0.41.0 |
| ClickHouse | v23.12 |
| Replay rate | 5,000 EPS (fixed) |
| Warm-up discard | 30 seconds |
| Repetitions | n = 3 |
| Flush interval (hashing) | T_flush = 60s |
| Datasets | CIC-IDS2017, UNSW-NB15 |
