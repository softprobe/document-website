---
title: Query sessions with StarRocks
---

# Query sessions with StarRocks

Use StarRocks to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Give StarRocks read access to the snapshot bucket. Use the `FILES` table function against the Parquet file and configure its S3 credentials or IAM role for your deployment.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM FILES(
  "path" = "s3://my-bucket/blackbox/traces.parquet",
  "format" = "parquet"
)
WHERE session_id = 'session-123'
LIMIT 20;
```

[StarRocks setup and reference](https://docs.starrocks.io/docs/sql-reference/sql-functions/table-functions/files/)
