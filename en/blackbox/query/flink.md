---
title: Query sessions with Flink
---

# Query sessions with Flink

Use Flink to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

In the Flink SQL client, make the filesystem connector and Parquet format available to the runtime. Replace the file URI with a path readable by all Flink workers. The filesystem source reads a bounded snapshot by default.

```sql
CREATE TABLE blackbox_traces (
  session_id STRING,
  trace_id STRING,
  span_id STRING,
  service_name STRING,
  http_response_status_code INT
) WITH (
  'connector' = 'filesystem',
  'path' = 'file:///path/to/traces.parquet',
  'format' = 'parquet'
);

SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Flink setup and reference](https://nightlies.apache.org/flink/flink-docs-stable/docs/connectors/table/formats/parquet/)
