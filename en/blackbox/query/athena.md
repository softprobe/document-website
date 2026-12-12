---
title: Query sessions with Amazon Athena
---

# Query sessions with Amazon Athena

Use Amazon Athena to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Put the Parquet snapshot in its own S3 prefix and grant Athena read access. In the Athena query editor, create an external table in your database, then query the session.

```sql
CREATE EXTERNAL TABLE blackbox_traces (
  session_id string,
  trace_id string,
  span_id string,
  service_name string,
  http_response_status_code int
)
STORED AS PARQUET
LOCATION 's3://my-bucket/blackbox/snapshot/';

SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_traces
WHERE session_id = 'session-123'
LIMIT 20;
```

For snapshots published to the AWS Glue Data Catalog as Iceberg tables, query the registered table in Athena. [Query Iceberg tables in Athena](https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg.html)

[Amazon Athena setup and reference](https://docs.aws.amazon.com/athena/latest/ug/parquet-serde.html)
