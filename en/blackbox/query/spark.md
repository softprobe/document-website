---
title: Query sessions with Spark
---

# Query sessions with Spark

Use Spark to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Run this in Spark SQL. The Spark driver and workers need access to the snapshot path. Replace the example path with your shared filesystem or object storage path.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM parquet.`/path/to/traces.parquet`
WHERE session_id = 'session-123'
LIMIT 20;
```

For Iceberg table snapshots, configure an Iceberg catalog in Spark and query its registered `catalog.schema.traces` table.

[Spark setup and reference](https://spark.apache.org/docs/latest/sql-data-sources-parquet.html)
