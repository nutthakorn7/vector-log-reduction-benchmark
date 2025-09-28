CREATE DATABASE IF NOT EXISTS logs;

CREATE TABLE IF NOT EXISTS logs.reduced
(
  ts DateTime,
  src_ip String,
  dst_ip String,
  event_id String,
  message String,
  profile LowCardinality(String),
  is_attack UInt8 DEFAULT 0
)
ENGINE = MergeTree
ORDER BY (ts, src_ip, dst_ip);
