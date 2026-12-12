---
title: Query sessions with Presto
---

# Query sessions with Presto

Use Presto to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

Configure the Presto Iceberg connector with the catalog that serves the workspace’s tables. Use the REST catalog type and set `iceberg.rest.uri` if the catalog exposes a REST endpoint. The query assumes your Presto catalog is named `iceberg`.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Presto Iceberg setup](https://prestodb.github.io/docs/current/connector/iceberg.html#rest-catalog)
