---
title: Query sessions with DataFusion
---

# Query sessions with DataFusion

Use a DuckLake connector to query the existing catalog and files from DataFusion.

In a Rust DataFusion app, create a metadata provider for the workspace’s DuckLake catalog. Register object storage in the runtime for a remote warehouse. Register the provider as a `DuckLakeCatalog` in your `SessionContext` and run the query against that catalog.

Replace `ducklake.main.traces` with the registered table name for your workspace. Replace `session-123` with a session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM ducklake.main.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[DataFusion DuckLake connector setup](https://github.com/datafusion-contrib/datafusion-ducklake#reading-a-catalog)
