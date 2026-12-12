---
title: Expose Blackbox tables through Iceberg
---

# Expose Blackbox tables through Iceberg

Connect an Iceberg engine to a catalog that exposes your Blackbox tables. A compatible catalog bridge translates the DuckLake snapshot into Iceberg metadata that points to the Parquet files already in your warehouse. The engine reads those files in place, while DuckLake continues to manage the source tables. [Iceberg REST catalog specification](https://iceberg.apache.org/rest-catalog-spec/)

Check that the bridge and engine support the source snapshot and table features. Give the engine read-only access to the existing warehouse paths.

## Connect a catalog

1. Identify the workspace’s DuckLake catalog, metadata schema, and warehouse location. Start with one workspace and use read-only engine access scoped to that workspace’s tables and files.
2. Choose an integration that supports your DuckLake version, table features, and the catalog protocol your engine expects. [DuckIceLake](https://github.com/KellerKev/duckicelake) is one separately deployed REST bridge for PostgreSQL-backed DuckLake. Configure the bridge to publish the workspace’s tables and keep its metadata in sync with DuckLake commits and retention, or use an existing Iceberg catalog integration that serves those tables.
3. Open the [guide for your query engine](/en/blackbox/query/#query-engines). Give it the catalog connection and the namespace and table you want to read. For an Iceberg REST integration, use the bridge’s URL and credentials.

For Trino and ClickHouse against PostgreSQL and S3, follow the [patched DuckIceLake v2 example](https://github.com/softprobe/blackbox/tree/dd9a0d560fcacfda4c445020fe47492053fb2786/examples/iceberg). Flush inlined DuckLake changes before querying the latest snapshot through Iceberg. Use direct DuckLake SQL for snapshots that still need row-level visibility.

## Verify a session and its data file

Pick a captured session whose spans have reached Parquet. In [Trino](/en/blackbox/query/trino), run this query against the Iceberg catalog you configured. Replace the catalog, namespace, and session ID with your own. The `data_file` column identifies the Parquet file Trino read for each span. [Trino Iceberg metadata columns](https://trino.io/docs/current/connector/iceberg.html#metadata-columns)

```sql
SELECT trace_id, span_id, "$path" AS data_file
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

In [DuckDB](/en/blackbox/query/duckdb), attach the workspace’s DuckLake catalog. Substitute the path returned by Trino and use the DuckLake snapshot that backs the Iceberg table. The example uses the attached catalog `blackbox` and the table schema `main`. To check a published snapshot, pass its DuckLake snapshot ID as `snapshot_version => <id>`. [DuckLake file metadata](https://www.ducklake.select/docs/stable/duckdb/metadata/list_files)

```sql
SELECT data_file
FROM ducklake_list_files('blackbox', 'traces', schema => 'main')
WHERE data_file = 's3://example-warehouse/path/to/trace-file.parquet';
```

Look for the same trace and span IDs in Explorer and the same Parquet path in both query results. This confirms that the Iceberg read uses the warehouse file Blackbox already wrote.
