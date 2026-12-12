---
title: Query sessions with Snowflake
---

# Query sessions with Snowflake

Use Snowflake to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Set up a Snowflake external stage named `BLACKBOX_STAGE` that can read the snapshot and uses a Parquet file format. Run this query in a worksheet.

```sql
SELECT $1:trace_id::STRING AS trace_id,
       $1:span_id::STRING AS span_id,
       $1:service_name::STRING AS service_name,
       $1:http_response_status_code::INTEGER AS http_response_status_code
FROM @BLACKBOX_STAGE/traces.parquet
WHERE $1:session_id::STRING = 'session-123'
LIMIT 20;
```

Use an external or Iceberg table when you want a named SQL table for repeated queries.

[Snowflake setup and reference](https://docs.snowflake.com/en/user-guide/querying-stage)
