---
title: Query sessions with Hive
---

# Query sessions with Hive

Use Hive to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

Use Hive’s Iceberg storage handler with the metastore where your workspace’s Iceberg tables are registered. If you use a separate Iceberg catalog, connect it through Hive’s Iceberg catalog configuration before querying the table.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Hive Iceberg setup](https://iceberg.apache.org/docs/latest/hive/)
