---
title: Query sessions with Dremio
---

# Query sessions with Dremio

Use Dremio to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Add a read-only object storage source named `blackbox_s3`. Format the snapshot file as Parquet in the source and query the dataset in the SQL editor. Replace the source, bucket, and path with your own.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_s3."my-bucket"."blackbox"."traces.parquet"
WHERE session_id = 'session-123'
LIMIT 20;
```

[Dremio setup and reference](https://docs.dremio.com/current/data-sources/object/s3/)
