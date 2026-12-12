---
title: Query sessions with StarRocks
---

# Query sessions with StarRocks

Use StarRocks to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

Create a StarRocks Iceberg external catalog that points to the workspace’s catalog. For Iceberg REST, set `iceberg.catalog.type` to `rest` and use the catalog endpoint provided by your deployment.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[StarRocks Iceberg setup](https://docs.starrocks.io/docs/data_source/catalog/iceberg)
