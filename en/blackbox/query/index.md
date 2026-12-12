---
title: Query your sessions
---

# Query your sessions

To follow the examples with the same data, complete the [Travel OTA v3.0.0 journey](/en/blackbox/end-to-end-session-tracing). Copy the session ID and UTC time window from Explorer. Follow the search, booking, and pay-and-issue spans in each tool.

| Your task | Start here |
| --- | --- |
| Open a session, replay the browser, follow calls, or run SQL in the browser | [Softprobe Explorer](/en/blackbox/query/explorer) |
| Ask a coding agent to find a session and explain what happened | [MCP](/en/blackbox/query/mcp) |
| Search sessions and traces from scripts or internal tools | [HTTP API](/en/blackbox/query/http-api) |
| Explore traces and logs with your existing observability tools | [Grafana](/en/blackbox/query/grafana), [TraceQL](/en/blackbox/query/traceql), [LogQL](/en/blackbox/query/logql) |
| Analyze sessions across a time range with your own engine | [Query engines](#query-engines) |

## Connect an external engine

Blackbox stores session data in Parquet, with DuckLake managing the tables and their snapshots. Use read-only access to query the existing warehouse files in place.

- **Connect directly to DuckLake.** If your engine has a compatible DuckLake connector, give it access to the workspace catalog and warehouse. [DuckDB](/en/blackbox/query/duckdb) shows how to attach a local SQLite or self-hosted PostgreSQL catalog.
- **Connect through Iceberg.** If your engine reads Iceberg, use a catalog integration that exposes the Blackbox tables as Iceberg metadata pointing to the existing files. [Configure an Iceberg catalog](/en/blackbox/query/iceberg).


Choose your engine below for connection details and a sample session query.

## Query engines {#query-engines}

| Engine | Travel OTA query scope |
| --- | --- |
| [Amazon Athena](/en/blackbox/query/athena) | Setup guide for Athena, Glue and S3. The managed session check requires a workgroup and a catalog over the original files. |
| [BigQuery](/en/blackbox/query/bigquery) | Setup guide for a Lakehouse catalog and Cloud Storage metadata. The managed session check requires a catalog over the original files. |
| [ClickHouse](/en/blackbox/query/clickhouse) | 26.11.17.11 reads Iceberg metadata over the original files. Verified nanosecond UTC filters, standard pruning and HTTP bodies. |
| [Databricks](/en/blackbox/query/databricks) | Setup guide for Unity Catalog federation. The managed session check requires a compatible external catalog and SQL warehouse. |
| [DataFusion](/en/blackbox/query/datafusion) | 54.0.0 reads scalar spans and HTTP bodies through the Iceberg table provider and original files. The native DuckLake connector has a VARIANT type limitation. |
| [Dremio](/en/blackbox/query/dremio) | Setup guide for the Enterprise or Cloud Iceberg REST catalog. The session check requires a scoped instance. |
| [DuckDB](/en/blackbox/query/duckdb) | 2.0.1 attaches the original DuckLake catalog read-only. Verified full session data with nanosecond UTC filters. |
| [Flink](/en/blackbox/query/flink) | 2.3.1 uses Iceberg batch reads over the original files. Verified nanosecond UTC filters and HTTP bodies. |
| [Hive](/en/blackbox/query/hive) | 4.2.1 with Parquet 1.18.2 loaded first reads scalar spans and HTTP bodies through the Iceberg storage handler. |
| [Impala](/en/blackbox/query/impala) | 4.5.3 uses a scalar Iceberg projection with its metastore. Verified HTTP bodies and original file paths. |
| [Polars](/en/blackbox/query/polars) | 1.42.1 receives the filtered result from DuckDB 2.0.1 and the live DuckLake catalog. Verified nanosecond UTC filters and HTTP bodies. |
| [Presto](/en/blackbox/query/presto) | 0.300 reads scalar spans and HTTP bodies through Iceberg. Choose DuckDB when the query needs nanosecond timestamps. |
| [Snowflake](/en/blackbox/query/snowflake) | Setup guide for a catalog-linked database and an external Iceberg table. The managed session check requires a catalog over the original files. |
| [Spark](/en/blackbox/query/spark) | 4.1.4 uses DuckDB JDBC for the full schema and nanosecond UTC filters. Its native Iceberg row reader verifies scalar spans and HTTP bodies. |
| [StarRocks](/en/blackbox/query/starrocks) | 4.2.0 uses an unpartitioned Iceberg metadata projection. Verified scalar spans, HTTP bodies and original file paths. |
| [Trino](/en/blackbox/query/trino) | 484 uses the Iceberg bridge over the original files. Verified nanosecond UTC filters, HTTP bodies and original file paths. |

For recurring filters on attributes such as `user.id` and `order.id`, see [column promotion](/en/blackbox/query/column-promotion).
