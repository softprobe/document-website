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

Blackbox stores session data in Parquet, with DuckLake managing the tables and their snapshots. Choose between querying the live table and making a bounded copy.

- **Connect directly to DuckLake.** If your engine has a compatible DuckLake connector, give it access to the workspace catalog and warehouse. [DuckDB](/en/blackbox/query/duckdb) shows how to attach a local SQLite or self-hosted PostgreSQL catalog.
- **Connect through Iceberg.** If your engine reads Iceberg, use a catalog integration that exposes the Blackbox tables as Iceberg metadata pointing to the existing files. [Configure an Iceberg catalog](/en/blackbox/query/iceberg).

- **Export a snapshot.** Use DuckDB to [export one session to a Parquet file](/en/blackbox/query/export-parquet). Spark, DataFusion, or another Parquet reader can query the file independently of the warehouse. Run a new export to include later data.

Choose your engine below for connection details and a sample session query.

## Query engines {#query-engines}

- [Amazon Athena](/en/blackbox/query/athena)
- [BigQuery](/en/blackbox/query/bigquery)
- [ClickHouse](/en/blackbox/query/clickhouse)
- [Databricks](/en/blackbox/query/databricks)
- [DataFusion](/en/blackbox/query/datafusion)
- [Dremio](/en/blackbox/query/dremio)
- [DuckDB](/en/blackbox/query/duckdb)
- [Flink](/en/blackbox/query/flink)
- [Hive](/en/blackbox/query/hive)
- [Impala](/en/blackbox/query/impala)
- [Polars](/en/blackbox/query/polars)
- [Presto](/en/blackbox/query/presto)
- [Snowflake](/en/blackbox/query/snowflake)
- [Spark](/en/blackbox/query/spark)
- [StarRocks](/en/blackbox/query/starrocks)
- [Trino](/en/blackbox/query/trino)

For recurring filters on attributes such as `user.id` and `order.id`, see [column promotion](/en/blackbox/query/column-promotion).
