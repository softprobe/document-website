---
title: Query sessions with Dremio
---

# Query sessions with Dremio

Use Dremio to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

Add the workspace’s Iceberg REST catalog as a Dremio source. Give the source access to the catalog and the storage it references. In the SQL editor, query the workspace table through the source.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Dremio Iceberg setup](https://docs.dremio.com/current/data-sources/lakehouse-catalogs/iceberg-rest-catalog/)
