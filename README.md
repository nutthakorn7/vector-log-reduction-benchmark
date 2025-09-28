# Vector Log Reduction Benchmark

Reproducible benchmark of lightweight log-reduction techniques using **Vector** on public security datasets (CIC-IDS2017, UNSW-NB15).
This artifact provides Docker-based setup, Vector profiles (filter / prune / sample / template-hash), and Python scripts for log replay and basic metrics.

> DOI: **TBD (assigned upon acceptance)**  
> Repository: https://github.com/nutthakorn7/vector-log-reduction-benchmark

## Techniques
- **Baseline** — no reduction, reference.
- **Filter-only** — drops low-value events (e.g., success logons, heartbeats).
- **Field pruning** — keeps a minimal schema (timestamp, src_ip, dst_ip, event_id).
- **Sampling (10%)** — Bernoulli sampling with p = 0.1.
- **Template hashing** — SHA-1 digest of normalized message text to reduce redundancy.

## Quick Start

### 1) Prerequisites
- Docker & Docker Compose
- Python 3.10+

### 2) Start services
```bash
docker compose up -d
```

### 3) Initialize ClickHouse (once)
```bash
docker exec -i clickhouse bash -lc "clickhouse-client --multiquery < /docker-entrypoint-initdb.d/init.sql"
```

### 4) Prepare dataset
Create `data/` and put a CSV or JSONL with columns:
`timestamp, src_ip, dst_ip, event_id, message, is_attack`

### 5) Replay (choose a profile)
```bash
python scripts/replay.py --input data/cicids_sample.csv --format csv --profile baseline
python scripts/replay.py --input data/cicids_sample.csv --format csv --profile filter
python scripts/replay.py --input data/cicids_sample.csv --format csv --profile prune
python scripts/replay.py --input data/cicids_sample.csv --format csv --profile sample
python scripts/replay.py --input data/cicids_sample.csv --format csv --profile hash
```

### 6) Query metrics
```bash
docker exec -i clickhouse clickhouse-client -q "SELECT profile, count() AS events FROM logs.reduced GROUP BY profile ORDER BY events DESC"
docker exec -i clickhouse clickhouse-client -q "SELECT profile, sum(if(is_attack=1,1,0)) AS malicious FROM logs.reduced GROUP BY profile"
```

## Repository Layout
```
vector-log-reduction-benchmark/
├─ README.md
├─ docker-compose.yml
├─ LICENSE
├─ CITATION.cff
├─ requirements.txt
├─ docs/metrics.md
├─ .github/workflows/ci.yml
├─ clickhouse/init.sql
├─ vector/configs/
│  ├─ baseline.toml
│  ├─ filter.toml
│  ├─ prune.toml
│  ├─ sample.toml
│  └─ hash.toml
└─ scripts/replay.py
```

## Reproducibility Statement
All **Vector TOML configs**, **replay scripts**, and **ClickHouse DDL** are provided.  
A DOI will be minted upon acceptance (Zenodo/GitHub release).

## Citation
See `CITATION.cff` for a citable reference.
# vector-log-reduction-benchmark
