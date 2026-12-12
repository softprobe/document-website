---
title: Query sessions with ClickHouse
---

# Query sessions with ClickHouse

Use an Iceberg REST catalog to query Blackbox’s existing Parquet files from ClickHouse. [Set up an Iceberg catalog integration](/en/blackbox/query/iceberg).

ClickHouse `26.11.17.11` was verified against an Iceberg v2 table from a locally corrected DuckIceLake `4de2eab`. The unmodified revision omits the source ID and transform from partition fields in the Avro manifests and writes microsecond bounds for nanosecond timestamps. Use a catalog that publishes complete manifest partition specs and accurate nanosecond bounds before running this example. [Iceberg partition specification](https://iceberg.apache.org/spec/#partition-specs).

The example uses an OAuth client and separate read-only credentials for S3-compatible storage. Substitute your catalog URL, warehouse, token URL, namespace scopes, and storage settings. Run `CREATE DATABASE` with `allow_database_iceberg` enabled on this ClickHouse version. [ClickHouse Iceberg setup](https://clickhouse.com/docs/reference/engines/database-engines/datalake).

```sql
SET allow_database_iceberg = 1;

CREATE DATABASE blackbox_lake
ENGINE = DataLakeCatalog('https://iceberg.example.com')
SETTINGS catalog_type = 'rest',
         warehouse = 'blackbox',
         oauth_server_uri = 'https://iceberg.example.com/v1/oauth/tokens',
         catalog_credential = 'client-id:client-secret',
         auth_scope = '<read-only-namespace-scope>',
         vended_credentials = 0,
         storage_endpoint = 'https://s3.example.com',
         region = 'us-east-1',
         aws_access_key_id = '<access-key-id>',
         aws_secret_access_key = '<secret-access-key>';
```

Replace `telemetry.traces`, `session-123`, and the UTC bounds with your table, session ID, and trip window from Explorer. `_path` identifies the original warehouse file behind each span. Check the search, booking, order lookup, and pay-and-issue spans and their captured bodies.

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body,
       _path AS data_file
FROM blackbox_lake.`telemetry.traces`
WHERE session_id = 'session-123'
  AND timestamp >= toDateTime64('2026-12-12 06:12:36.872593', 9, 'UTC')
  AND timestamp < toDateTime64('2026-12-12 06:12:48.167631', 9, 'UTC')
ORDER BY timestamp, trace_id, span_id;
```
