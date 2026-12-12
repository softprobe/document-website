---
title: Query sessions with DuckDB
---

# Query sessions with DuckDB

Use DuckDB to query the current DuckLake snapshot for a workspace. Capture a session and copy its ID from Explorer before you start. For SQL in the browser, open [Explorer’s built-in SQL page](/en/blackbox/query/explorer#run-sql-in-explorer).

## Open the catalog

On the host where you ran `blackbox up`, open DuckDB with DuckLake and SQLite extensions compatible with your Blackbox release. Replace the absolute path with your `catalog.sqlite` path. The default is `~/.blackbox/catalog.sqlite`; a custom `--data-dir` places the file in that directory.

```sql
INSTALL ducklake;
LOAD ducklake;
INSTALL sqlite;
LOAD sqlite;
ATTACH 'ducklake:sqlite:/absolute/path/to/catalog.sqlite' AS blackbox (READ_ONLY);
SHOW ALL TABLES;
```

If you are using the extension bundled with Blackbox, load it with `LOAD '/absolute/path/to/lib/ducklake.duckdb_extension'` in a matching DuckDB version in place of the first two statements.

Use the catalog, schema, and table name returned for `traces` in the following query. This example uses the `main` schema. Replace `session-123` with the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox.main.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

For [self-hosted PostgreSQL catalogs](/en/blackbox/self-hosting), attach with the workspace's catalog schema and warehouse path and give DuckDB read access to both. In shared storage, filter by `workspace_id` as well as `session_id`. Direct catalog access uses your database and storage permissions. [PostgreSQL catalog setup](https://github.com/softprobe/thelake/blob/main/docs/how-to/adhoc-duckdb.md)

## Prepare a Parquet snapshot {#prepare-a-parquet-snapshot}

To query the same session in a Parquet reader, write its committed rows to a file. Run the example against the same catalog and apply the workspace filter when needed. Choose an unused output path.

```sql
COPY (
  SELECT session_id, trace_id, span_id, service_name, http_response_status_code,
         http_request_body, http_response_body
  FROM blackbox.main.traces
  WHERE session_id = 'session-123'
) TO 'traces.parquet' (FORMAT PARQUET);
```

Put this file in storage readable by your engine. Use a DuckLake- or Iceberg-aware reader for table snapshots so catalog metadata can determine which rows are current after compaction or deletion.

[DuckLake catalog options](https://www.ducklake.select/docs/stable/duckdb/usage/choosing_a_catalog_database)
