---
title: Query sessions with BigQuery
---

# Query sessions with BigQuery

Use BigQuery to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Put the snapshot in a Google Cloud Storage bucket in a location compatible with the BigQuery dataset. Give the querying identity permission to read the files and create an external table.

```sql
CREATE EXTERNAL TABLE `my-project.analytics.blackbox_traces`
OPTIONS (
  format = 'PARQUET',
  uris = ['gs://my-bucket/blackbox/traces.parquet']
);

SELECT trace_id, span_id, service_name, http_response_status_code
FROM `my-project.analytics.blackbox_traces`
WHERE session_id = 'session-123'
LIMIT 20;
```

[BigQuery setup and reference](https://docs.cloud.google.com/bigquery/docs/external-data-cloud-storage)
