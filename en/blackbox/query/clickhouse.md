---
title: Query sessions with ClickHouse
---

# Query sessions with ClickHouse

Use ClickHouse to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

Connect the Iceberg REST catalog that exposes your workspace with a ClickHouse `DataLakeCatalog` database. Give ClickHouse access to the catalog and the storage it references. The example uses `blackbox_lake` as the database and `telemetry` as the Iceberg namespace.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_lake.`telemetry.traces`
WHERE session_id = 'session-123'
LIMIT 20;
```

[ClickHouse Iceberg setup](https://clickhouse.com/docs/reference/engines/database-engines/datalake)
