---
title: Query sessions with Flink
---

# Query sessions with Flink

Use Flink to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

In the Flink SQL client, load the Iceberg runtime for your Flink version. Configure an Iceberg catalog pointing to the workspace’s tables, then query the registered table in batch mode.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Flink Iceberg setup](https://iceberg.apache.org/docs/latest/flink-configuration/)
