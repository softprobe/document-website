---
title: Query sessions with Snowflake
---

# Query sessions with Snowflake

Use an existing Iceberg catalog or metadata JSON that refers to the original DuckLake files. Snowflake supports nanosecond timestamps and `VARIANT` in Iceberg v3. The Blackbox demo's managed-engine comparison is pending. For the verified demo path, [query DuckLake directly with DuckDB](/en/blackbox/query/duckdb). [Snowflake Iceberg v3 support](https://docs.snowflake.com/en/user-guide/tables-iceberg-v3-specification-support)

Use an existing catalog-linked database for a compatible external Iceberg REST catalog. For a fixed snapshot published as Iceberg files, configure a catalog integration for files in object storage and an external volume with `ALLOW_WRITES = FALSE`. Set `METADATA_FILE_PATH` to the existing snapshot metadata JSON relative to that volume. The metadata and manifests must still point to the original Parquet objects. [Catalog-linked database](https://docs.snowflake.com/en/user-guide/tables-iceberg-catalog-linked-database) · [Read-only external volume](https://docs.snowflake.com/en/sql-reference/sql/create-external-volume) · [Register existing Iceberg files](https://docs.snowflake.com/en/sql-reference/sql/create-iceberg-table-iceberg-files)

```sql
CREATE ICEBERG TABLE blackbox_lake.telemetry.traces
  EXTERNAL_VOLUME = 'BLACKBOX_READ_ONLY'
  CATALOG = 'BLACKBOX_METADATA'
  METADATA_FILE_PATH = 'telemetry/traces/metadata/v57.metadata.json';
```

In a worksheet, substitute the registered table name and the session ID and UTC bounds from Explorer. Check the registered Iceberg files and compare the object paths to the DuckLake snapshot before accepting the result. [Snowflake file inventory](https://docs.snowflake.com/en/sql-reference/functions/iceberg_table_files)

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM blackbox_lake.telemetry.traces
WHERE session_id = 'session-123'
  AND timestamp >= TO_TIMESTAMP_NTZ('2026-12-12 06:12:00')
  AND timestamp < TO_TIMESTAMP_NTZ('2026-12-12 06:15:00')
ORDER BY timestamp, trace_id, span_id;
```
