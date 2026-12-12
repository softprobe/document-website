---
title: Query sessions with Snowflake
---

# Query sessions with Snowflake

Use Snowflake to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

Use a Snowflake catalog integration for the workspace’s Iceberg REST catalog. Expose the table in a catalog-linked database or register it as an externally managed Iceberg table. Run the query in a worksheet using the registered Snowflake name.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_lake.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Snowflake Iceberg setup](https://docs.snowflake.com/en/user-guide/tables-iceberg-configure-catalog-integration-rest)
