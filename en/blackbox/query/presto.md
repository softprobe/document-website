---
title: Query sessions with Presto
---

# Query sessions with Presto

Presto 0.300 can query span IDs, services, HTTP statuses and captured bodies from the original DuckLake files through a scalar Iceberg REST catalog. The full Blackbox schema includes `timestamp_ns`, which this Presto version cannot map. Use DuckDB or Trino for typed nanosecond time filters. [DuckDB](/en/blackbox/query/duckdb) · [Trino](/en/blackbox/query/trino)

## Configure the REST catalog

Start with the unpartitioned Iceberg v2 metadata for a retained source snapshot. Run the read-only scalar catalog on the host where Presto runs. It serves the projected schema and keeps the original manifests and object paths. Both the catalog service and Presto need read access to the objects they use. [Run the scalar catalog and session verifier](https://github.com/softprobe/blackbox/tree/feat/rc/examples/iceberg#read-scalar-session-data-with-presto)

Save the catalog settings as `iceberg.properties`. Replace the REST URL with the address printed by the scalar catalog. For S3-compatible storage, set `hive.s3.endpoint` and `hive.s3.path-style-access` in the connector configuration. [Presto Iceberg configuration](https://prestodb.github.io/docs/current/connector/iceberg.html#rest-catalog)

```properties
connector.name=iceberg
iceberg.catalog.type=rest
iceberg.rest.uri=http://127.0.0.1:8181
```

## Verify the original files

Replace the schema, snapshot number and session ID with those from your workspace.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code,
       http_request_body, http_response_body, "$path"
FROM iceberg.telemetry.traces FOR VERSION AS OF BIGINT '57'
WHERE session_id = '12345678-1234-1234-1234-123456789abc'
ORDER BY trace_id, span_id;
```

The verifier compared Presto with direct read-only DuckLake at snapshot 57. All 71 Travel OTA spans and 14 HTTP body pairs matched. The `"$path"` column matched the original Parquet file for each span.
