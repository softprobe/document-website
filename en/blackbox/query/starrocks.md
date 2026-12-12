---
title: Query sessions with StarRocks
---

# Query sessions with StarRocks

StarRocks can read compatible Iceberg tables in place. The StarRocks `4.1.9` connector maps the nanosecond timestamp type (`timestamp_ns`) in Blackbox’s demo table to an unknown type. The scalar-only query below still needs verification against that table. [StarRocks Iceberg type mapping](https://github.com/StarRocks/starrocks/blob/4.1.9/fe/fe-core/src/main/java/com/starrocks/connector/ColumnTypeConverter.java#L732).

Create an external catalog using the [Iceberg REST catalog integration](/en/blackbox/query/iceberg) for your workspace. This example uses OAuth client credentials for the catalog and separate read-only credentials for S3-compatible storage. Replace the example settings with your catalog, scope, and storage values. [StarRocks Iceberg catalog setup](https://docs.starrocks.io/docs/data_source/catalog/iceberg/).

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
    "aws.s3.enable_ssl" = "true",
    "aws.s3.enable_path_style_access" = "true",
    "aws.s3.access_key" = "<access-key-id>",
    "aws.s3.secret_key" = "<secret-access-key>"
);
```

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM blackbox_iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```
