---
title: Query sessions with Flink
---

# Query sessions with Flink

Use Flink batch SQL to read Blackbox’s existing Parquet files through an Iceberg REST catalog. [Set up an Iceberg catalog integration](/en/blackbox/query/iceberg).

The example was verified with Flink `2.3.1`, Iceberg Flink Runtime `1.12.0` for Flink `2.3`, the Iceberg AWS bundle `1.12.0`, and Hadoop client `3.4.3`. Flink reads the span timestamp as `TIMESTAMP(9)`. Use an Iceberg catalog that encodes column bounds in nanoseconds for this type. The [patched DuckIceLake v2 example](https://github.com/softprobe/blackbox/tree/dd9a0d560fcacfda4c445020fe47492053fb2786/examples/iceberg) publishes nanosecond bounds alongside the original warehouse paths. [Flink Iceberg setup](https://iceberg.apache.org/docs/latest/flink-configuration/).

Load the connector and storage dependencies in Flink. Open the SQL client and replace the catalog, OAuth and read-only S3 settings with your own.

```sql
SET 'execution.runtime-mode' = 'batch';
SET 'table.local-time-zone' = 'UTC';

CREATE CATALOG iceberg WITH (
    'type' = 'iceberg',
    'catalog-type' = 'rest',
    'uri' = 'https://iceberg.example.com',
    'warehouse' = 'blackbox',
    'rest.auth.type' = 'oauth2',
    'oauth2-server-uri' = 'https://iceberg.example.com/v1/oauth/tokens',
    'credential' = 'client-id:client-secret',
    'scope' = '<read-only-namespace-scope>',
    'io-impl' = 'org.apache.iceberg.aws.s3.S3FileIO',
    'client.region' = 'us-east-1',
    's3.endpoint' = 'https://s3.example.com',
    's3.access-key-id' = '<access-key-id>',
    's3.secret-access-key' = '<secret-access-key>',
    's3.path-style-access' = 'true'
);
```

Replace `telemetry.traces`, `session-123`, and the UTC bounds with your table, session ID, and trip window from Explorer. Check the search, booking, order lookup, and pay-and-issue spans and their captured bodies.

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
  AND `timestamp` >= TIMESTAMP '2026-12-12 06:12:36.872593'
  AND `timestamp` < TIMESTAMP '2026-12-12 06:12:48.167631'
ORDER BY `timestamp`, trace_id, span_id;
```
