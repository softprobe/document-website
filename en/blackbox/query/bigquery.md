---
title: Query sessions with BigQuery
---

# Query sessions with BigQuery

BigQuery Iceberg external tables exclude nanosecond timestamps and `variant`, including in the Iceberg v3 preview. The Blackbox `traces` table uses both types. Query the original Blackbox table through [DuckDB](/en/blackbox/query/duckdb). [BigQuery Iceberg limits](https://docs.cloud.google.com/bigquery/docs/iceberg-external-tables#limitations)

For an existing compatible Iceberg table, use the Lakehouse runtime catalog in BigQuery. If the table metadata is already in Cloud Storage, you can register an external table using that metadata URI. Both paths use the table's existing storage.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM `my-project.analytics.traces`
WHERE session_id = 'session-123'
LIMIT 20;
```

[BigQuery Iceberg setup](https://docs.cloud.google.com/bigquery/docs/iceberg-external-tables)
