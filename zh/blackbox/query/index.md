---
title: 查询会话
---

# 查询会话

要用同一份数据运行各个示例，请完成 [Travel OTA v3.0.0 行程](/zh/blackbox/end-to-end-session-tracing)，从 Explorer 复制会话 ID 和 UTC 时间范围。用不同工具查找同一会话的搜索、订座、支付和出票 span。

| 查询任务 | 从这里开始 |
| --- | --- |
| 打开会话、回放浏览器、追踪调用或在浏览器中运行 SQL | [Softprobe Explorer](/zh/blackbox/query/explorer) |
| 让编码 Agent 找到会话并解释发生了什么 | [MCP](/zh/blackbox/query/mcp) |
| 从脚本或内部工具搜索会话与 trace | [HTTP API](/zh/blackbox/query/http-api) |
| 用现有的可观测性工具查看 trace 和日志 | [Grafana](/zh/blackbox/query/grafana)、[TraceQL](/zh/blackbox/query/traceql)、[LogQL](/zh/blackbox/query/logql) |
| 用自己的引擎分析指定时间范围内的会话 | [查询引擎](#query-engines) |

## 连接外部引擎

Blackbox 将会话数据存为 Parquet 文件，由 DuckLake 管理表与快照。可以直接读取仓库中的表，也可以导出限定范围的快照。

- **直连 DuckLake。** 如果引擎有兼容的 DuckLake Connector，请为它配置工作区 Catalog 和仓库访问权限。[DuckDB 指南](/zh/blackbox/query/duckdb)介绍如何连接本机 SQLite Catalog 或自托管 PostgreSQL Catalog。
- **通过 Iceberg 连接。** 如果引擎支持 Iceberg，可通过 Catalog 集成提供指向现有文件的 Iceberg 元数据。[配置 Iceberg Catalog](/zh/blackbox/query/iceberg)。

- **导出快照。** 用 DuckDB 将[单个会话导出为 Parquet 文件](/zh/blackbox/query/export-parquet)，Spark、DataFusion 等工具可独立读取。需要更新的数据时重新导出。

从下方选择你的引擎，查看连接步骤和会话查询示例。

## 查询引擎 {#query-engines}

- [Amazon Athena](/zh/blackbox/query/athena)
- [BigQuery](/zh/blackbox/query/bigquery)
- [ClickHouse](/zh/blackbox/query/clickhouse)
- [Databricks](/zh/blackbox/query/databricks)
- [DataFusion](/zh/blackbox/query/datafusion)
- [Dremio](/zh/blackbox/query/dremio)
- [DuckDB](/zh/blackbox/query/duckdb)
- [Flink](/zh/blackbox/query/flink)
- [Hive](/zh/blackbox/query/hive)
- [Impala](/zh/blackbox/query/impala)
- [Polars](/zh/blackbox/query/polars)
- [Presto](/zh/blackbox/query/presto)
- [Snowflake](/zh/blackbox/query/snowflake)
- [Spark](/zh/blackbox/query/spark)
- [StarRocks](/zh/blackbox/query/starrocks)
- [Trino](/zh/blackbox/query/trino)

如果经常按 `user.id` 或 `order.id` 等属性筛选，可以查看[列提升指南](/zh/blackbox/query/column-promotion)。
