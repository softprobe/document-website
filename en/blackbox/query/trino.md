---
title: Query sessions with Trino
---

# Query sessions with Trino

Use a published Iceberg snapshot for catalog queries or [prepare a Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot) for file-backed queries. Replace `session-123` with a captured session ID.

For an Iceberg snapshot, configure Trino’s Iceberg connector with the catalog where the snapshot was published. In this example, the Trino catalog is `iceberg` and the namespace is `blackbox`.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM iceberg.blackbox.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

For Parquet files, register the snapshot directory as an external Parquet table in a Trino Hive catalog with access to the files. Query that table with the same filter. [Trino Hive connector](https://trino.io/docs/current/connector/hive.html)

[Trino setup and reference](https://trino.io/docs/current/connector/iceberg.html)
