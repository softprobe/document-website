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

## Connect to a PostgreSQL catalog {#connect-to-a-postgresql-catalog}

For a [self-hosted deployment](/en/blackbox/self-hosting) with PostgreSQL, attach the existing catalog in read-only mode. Open DuckDB with the compatible DuckLake and PostgreSQL extensions installed. Replace the host, database, user, and metadata schema with those for your workspace. Use a read-only database account and configure access to the warehouse files before running a query.

```sql
LOAD postgres;
ATTACH 'ducklake:postgres:host=db.example.com dbname=ducklake user=blackbox_reader'
  AS blackbox (READ_ONLY, METADATA_SCHEMA 'workspace_catalog_schema');
SHOW ALL TABLES;
```

Run the same session query against the `traces` table shown by `SHOW ALL TABLES`. In a shared warehouse, filter by `workspace_id` as well as `session_id`. DuckLake uses the catalog to resolve the active table snapshot and read the existing files in place. [PostgreSQL catalog setup](https://github.com/softprobe/thelake/blob/main/docs/how-to/adhoc-duckdb.md) · [DuckLake connection options](https://www.ducklake.select/docs/stable/duckdb/usage/connecting)
