---
title: Query sessions with Amazon Athena
---

# Query sessions with Amazon Athena

Athena reads compatible Iceberg v2 tables in place through AWS Glue. The Blackbox `traces` table uses the Iceberg v3 types `timestamp_ns` and `variant`. Query the original Blackbox table through [DuckDB](/en/blackbox/query/duckdb). [Athena Iceberg limits](https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg.html#querying-iceberg-considerations-and-limitations)

For an existing compatible v2 table, select its AWS Glue database. Give Athena read access to the catalog entry and original S3 objects. Run the query in the Athena editor.

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Amazon Athena Iceberg setup](https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg.html)
