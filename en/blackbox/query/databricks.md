---
title: Query sessions with Databricks
---

# Query sessions with Databricks

Use Databricks to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Store the Parquet snapshot in a Unity Catalog volume and grant your compute access. Replace the catalog, schema, and volume in the path below, then run the query in Databricks SQL.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM parquet.`/Volumes/catalog/schema/volume/traces.parquet`
WHERE session_id = 'session-123'
LIMIT 20;
```

If your deployment exposes the Iceberg snapshot as a Unity Catalog table, query its three-part table name in the same SQL editor.

[Databricks setup and reference](https://docs.databricks.com/aws/en/query/)
