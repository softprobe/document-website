---
title: Query sessions with Impala
---

# Query sessions with Impala

Use Impala to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

Connect Impala to the Hive Metastore that holds the workspace’s Iceberg table. When the table is already registered there, query it directly by database and table name.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Impala Iceberg setup](https://impala.apache.org/docs/build/html/topics/impala_iceberg.html)
