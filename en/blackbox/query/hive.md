---
title: Query sessions with Hive
---

# Query sessions with Hive

Use Hive to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Place the snapshot in a directory readable by Hive and register that directory as an external Parquet table. Use `LOCATION` to point to the directory containing the snapshot.

```sql
CREATE EXTERNAL TABLE blackbox_traces (
  session_id STRING,
  trace_id STRING,
  span_id STRING,
  service_name STRING,
  http_response_status_code INT
)
STORED AS PARQUET
LOCATION 'hdfs:///blackbox/snapshot/';

SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Hive setup and reference](https://hive.apache.org/docs/latest/language/languagemanual-ddl/)
