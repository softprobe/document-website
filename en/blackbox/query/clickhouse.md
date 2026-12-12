---
title: Query sessions with ClickHouse
---

# Query sessions with ClickHouse

Use ClickHouse to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Give ClickHouse read access to the S3 snapshot and run the query using the `s3` table function. Replace the URL with your object URL and configure S3 credentials in ClickHouse.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM s3('https://my-bucket.s3.amazonaws.com/blackbox/traces.parquet', 'Parquet')
WHERE session_id = 'session-123'
LIMIT 20;
```

For a published Iceberg snapshot, use a ClickHouse Iceberg reader for your storage backend. [ClickHouse Iceberg table functions](https://clickhouse.com/docs/sql-reference/table-functions/iceberg)

[ClickHouse setup and reference](https://clickhouse.com/docs/reference/functions/table-functions/s3)
