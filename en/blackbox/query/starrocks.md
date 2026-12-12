---
title: Query sessions with StarRocks
---

# Query sessions with StarRocks

StarRocks 4.2.0 was verified against the original Blackbox DuckLake files for scalar span fields and HTTP bodies. Use the [dedicated StarRocks example](https://github.com/softprobe/blackbox/tree/b8ce0bacece7450f51817873461ada87b92d65b7/examples/iceberg#read-session-payloads-with-starrocks) to publish Iceberg metadata without time partition transforms. StarRocks cannot query the demo table's nanosecond timestamp column. Use [DuckDB](/en/blackbox/query/duckdb) for nanosecond time filters.

Create an external catalog using the [Iceberg REST catalog integration](/en/blackbox/query/iceberg) prepared with the StarRocks example. This example uses OAuth client credentials for the catalog and separate read-only credentials for S3-compatible storage. Replace the example settings with your catalog, scope, and storage values. [StarRocks Iceberg catalog setup](https://docs.starrocks.io/docs/data_source/catalog/iceberg/).

```sql
CREATE EXTERNAL CATALOG blackbox_iceberg PROPERTIES (
    "type" = "iceberg",
    "iceberg.catalog.type" = "rest",
    "iceberg.catalog.uri" = "https://iceberg.example.com",
    "iceberg.catalog.warehouse" = "blackbox",
    "iceberg.catalog.security" = "oauth2",
    "iceberg.catalog.oauth2.server-uri" = "https://iceberg.example.com/v1/oauth/tokens",
    "iceberg.catalog.oauth2.credential" = "<client-id:client-secret>",
    "iceberg.catalog.oauth2.scope" = "<read-only-namespace-scope>",
    "iceberg.catalog.vended-credentials-enabled" = "false",
    "aws.s3.endpoint" = "https://s3.example.com",
    "aws.s3.region" = "us-east-1",
    "aws.s3.enable_ssl" = "true",
    "aws.s3.enable_path_style_access" = "true",
    "aws.s3.access_key" = "<access-key-id>",
    "aws.s3.secret_key" = "<secret-access-key>"
);
```

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body,
       `_file` AS data_file
FROM blackbox_iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

The `data_file` value identifies the original DuckLake Parquet file that contains the span. Use the verifier in the StarRocks example to compare the entire session with DuckDB at the same snapshot. [StarRocks Iceberg metadata columns](https://docs.starrocks.io/docs/data_source/catalog/iceberg/iceberg_meta_table/).
