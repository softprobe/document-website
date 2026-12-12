---
title: Query sessions with Presto
---

# Query sessions with Presto

Use Presto to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Configure a Presto Hive catalog and register the snapshot directory as a Parquet table in its metastore. This query assumes the table is called `hive.blackbox.traces`.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM hive.blackbox.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Presto setup and reference](https://prestodb.github.io/docs/current/connector/hive.html)
