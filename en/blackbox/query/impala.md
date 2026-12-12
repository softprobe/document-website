---
title: Query sessions with Impala
---

# Query sessions with Impala

Use Impala to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Run this in Impala with a snapshot file already on HDFS. Register an external Parquet table with the schema inferred from that file and use the snapshot directory as the table location.

```sql
CREATE EXTERNAL TABLE blackbox_traces
LIKE PARQUET 'hdfs:///blackbox/snapshot/traces.parquet'
STORED AS PARQUET
LOCATION 'hdfs:///blackbox/snapshot/';

SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Impala setup and reference](https://impala.apache.org/docs/build/html/topics/impala_parquet.html)
