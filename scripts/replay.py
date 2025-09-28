#!/usr/bin/env python3
import argparse, sys, time, json
from datetime import datetime
from tqdm import tqdm

def iter_rows_csv(p):
    import csv
    with open(p, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            yield row

def iter_rows_jsonl(p):
    with open(p, "r", encoding="utf-8") as f:
        for line in f:
            line=line.strip()
            if line:
                yield json.loads(line)

def main():
    import os
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--format", choices=["csv","jsonl"], required=True)
    ap.add_argument("--profile", choices=["baseline","filter","prune","sample","hash"], required=True)
    ap.add_argument("--eps", type=int, default=5000)
    args = ap.parse_args()

    gen = iter_rows_csv(args.input) if args.format=="csv" else iter_rows_jsonl(args.input)
    start = time.time(); sent = 0
    interval = 0.2; target = int(args.eps*interval); batch = []

    for row in tqdm(gen, desc=f"Replay({args.profile})", unit="ev"):
        ev = {
            "timestamp": row.get("timestamp") or row.get("ts") or datetime.utcnow().isoformat(),
            "src_ip": row.get("src_ip") or row.get("Src IP") or row.get("src"),
            "dst_ip": row.get("dst_ip") or row.get("Dst IP") or row.get("dst"),
            "event_id": row.get("event_id") or row.get("EventID") or row.get("proto") or "0",
            "message": row.get("message") or row.get("Msg") or row.get("payload") or "",
            "is_attack": int(row.get("is_attack") or row.get("Label") in ("1","attack","Attack") or row.get("label") in ("1","attack"))
        }
        batch.append(ev)
        if len(batch) >= target:
            for e in batch:
                sys.stdout.write(json.dumps(e, ensure_ascii=False) + "\n")
            sys.stdout.flush()
            sent += len(batch); batch.clear(); time.sleep(interval)

    if batch:
        for e in batch:
            sys.stdout.write(json.dumps(e, ensure_ascii=False) + "\n")
        sys.stdout.flush(); sent += len(batch)

    dur = max(1e-9, time.time()-start)
    print(f"\nSent {sent} events in {dur:.1f}s (~{sent/dur:.0f} EPS)", file=sys.stderr)

if __name__ == "__main__":
    main()
