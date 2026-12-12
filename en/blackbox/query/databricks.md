---
title: Query sessions with Databricks
---

# Query sessions with Databricks

Use Databricks to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

Use Lakehouse Federation to expose the workspace’s Iceberg table in Unity Catalog. Create a foreign catalog for a supported source such as AWS Glue, and grant your SQL warehouse access to the table’s storage. Run the query in Databricks SQL.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_lake.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Databricks Iceberg setup](https://docs.databricks.com/aws/en/tables/foreign)
