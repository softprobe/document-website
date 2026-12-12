---
title: Query sessions with BigQuery
---

# Query sessions with BigQuery

Use BigQuery to query the workspace’s Iceberg table in place. Start with an [Iceberg catalog integration](/en/blackbox/#query-your-sessions) that exposes your Blackbox tables.

Query the workspace’s Iceberg table through the Lakehouse runtime catalog in BigQuery. For an existing Iceberg metadata file on Cloud Storage, you can instead create an Iceberg external table using that metadata URI. Run the query against the BigQuery table after it is registered.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM `my-project.analytics.traces`
WHERE session_id = 'session-123'
LIMIT 20;
```

[BigQuery Iceberg setup](https://docs.cloud.google.com/bigquery/docs/iceberg-external-tables)
