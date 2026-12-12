---
title: Export one session to Parquet
---

# Export one session to Parquet

Export a snapshot of a [Travel OTA v3.0.0 session](/en/blackbox/end-to-end-session-tracing) for a query engine that reads Parquet. The export copies one session into a new file. DuckLake resolves which rows were visible at the selected snapshot, including inlined rows and deletes. Keep the export restricted to people who can access the session and its captured payloads.

## Export a snapshot with DuckDB

1. [Attach your workspace catalog read-only as `blackbox`](/en/blackbox/query/duckdb).
2. Obtain the session ID and UTC time window from Explorer. Run `SELECT * FROM ducklake_snapshots('blackbox') ORDER BY snapshot_id DESC LIMIT 1;` and record the snapshot ID.
3. Replace snapshot version `42`, workspace and session IDs, UTC boundaries, and the output path below. Use the schema that contains your traces table. The query uses `blackbox.main.traces` and selects a half-open time window.

```sql
COPY (
  SELECT workspace_id, session_id, trace_id, span_id, parent_span_id,
         service_name, span_kind, epoch_ns(timestamp) AS start_ns,
         http_request_method, http_request_path, http_response_status_code,
         http_request_body, http_response_body,
         CAST(to_json(attributes) AS VARCHAR) AS attributes_json
  FROM blackbox.main.traces AT (VERSION => 42)
  WHERE workspace_id = 'your-workspace-id'
    AND session_id = 'your-session-id'
    AND timestamp >= TIMESTAMP_NS '2026-12-12 14:00:00'
    AND timestamp < TIMESTAMP_NS '2026-12-12 15:00:00'
  ORDER BY timestamp, trace_id, span_id
) TO '/absolute/path/to/travel-session.parquet' (FORMAT PARQUET);
```

The timestamp literals use the warehouse's UTC clock. The export represents span start times as epoch nanoseconds and span attributes as JSON text. Request and response bodies use the values captured by Blackbox, including any redactions. [DuckLake snapshot queries](https://ducklake.select/docs/stable/duckdb/usage/time_travel)

## Compare results across engines

Read the file with [Spark](/en/blackbox/query/spark), [Trino](/en/blackbox/query/trino), or [DataFusion](/en/blackbox/query/datafusion). Compare the IDs and REST operations with the session in Explorer, including the search, booking and pay-and-issue spans. Keep the workspace, time window and DuckLake snapshot ID with the exported file. Export again when you need a newer snapshot.
