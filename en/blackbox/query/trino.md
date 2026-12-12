---
title: Query sessions with Trino
---

# Query sessions with Trino

Use a DuckLake connector to query the existing catalog and files from Trino.

Install a Trino DuckLake connector that supports your Trino version, DuckLake catalog version, and table schema. Configure its catalog connection and storage access for the workspace. Use the catalog name from your Trino configuration in the query.

Replace `ducklake.main.traces` with the registered table name for your workspace. Replace `session-123` with a session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM ducklake.main.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Trino DuckLake connector setup](https://ducklake.select/docs/stable/#list-of-ducklake-clients)

If your workspace already [exposes its tables through Iceberg](/en/blackbox/query/iceberg), [configure Trino’s Iceberg catalog](https://trino.io/docs/current/connector/iceberg.html) and use its catalog and namespace in the same query.
