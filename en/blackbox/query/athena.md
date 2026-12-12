---
title: Query sessions with Amazon Athena
---

# Query sessions with Amazon Athena

Use Amazon Athena to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

Select the AWS Glue Data Catalog and database where the workspace’s Iceberg table is registered. Give Athena read access to the catalog entry and its S3 data. Run the query in the Athena editor.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Amazon Athena Iceberg setup](https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg.html)
