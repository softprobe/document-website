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

Blackbox 将会话数据存为 Parquet 文件，由 DuckLake 管理表与快照。通过只读连接原位查询仓库中的现有文件。

- **直连 DuckLake。** 如果引擎有兼容的 DuckLake Connector，请为它配置工作区 Catalog 和仓库访问权限。[DuckDB 指南](/zh/blackbox/query/duckdb)介绍如何连接本机 SQLite Catalog 或自托管 PostgreSQL Catalog。
- **通过 Iceberg 连接。** 如果引擎支持 Iceberg，可通过 Catalog 集成提供指向现有文件的 Iceberg 元数据。[配置 Iceberg Catalog](/zh/blackbox/query/iceberg)。

从下方选择你的引擎，查看连接步骤和会话查询示例。

## 查询引擎 {#query-engines}

| 引擎 | Travel OTA 查询范围 |
| --- | --- |
| [Amazon Athena](/zh/blackbox/query/athena) | 提供 Athena、Glue 和 S3 的配置步骤。会话验证需要可读取原始文件的工作组和 Catalog。 |
| [BigQuery](/zh/blackbox/query/bigquery) | 提供 Lakehouse Catalog 和 Cloud Storage 元数据的配置步骤。会话验证需要指向原始文件的 Catalog。 |
| [ClickHouse](/zh/blackbox/query/clickhouse) | 26.11.17.11 通过 Iceberg 元数据读取原始文件。已验证纳秒级 UTC 筛选、标准文件剪枝和 HTTP 消息体。 |
| [Databricks](/zh/blackbox/query/databricks) | 提供 Unity Catalog 联邦配置步骤。会话验证需要兼容的外部 Catalog 和 SQL Warehouse。 |
| [DataFusion](/zh/blackbox/query/datafusion) | 54.0.0 通过 Iceberg 表提供程序读取原始文件中的标量 span 字段和 HTTP 消息体。原生 DuckLake Connector 存在 VARIANT 类型限制。 |
| [Dremio](/zh/blackbox/query/dremio) | 提供 Enterprise 或 Cloud 的 Iceberg REST Catalog 配置步骤。会话验证需要具备权限的实例。 |
| [DuckDB](/zh/blackbox/query/duckdb) | 2.0.1 以只读方式连接原始 DuckLake Catalog。已通过纳秒级 UTC 筛选验证完整会话数据。 |
| [Flink](/zh/blackbox/query/flink) | 2.3.1 通过 Iceberg 批量读取原始文件。已验证纳秒级 UTC 筛选和 HTTP 消息体。 |
| [Hive](/zh/blackbox/query/hive) | 4.2.1 优先加载 Parquet 1.18.2，通过 Iceberg Storage Handler 读取标量 span 字段和 HTTP 消息体。 |
| [Impala](/zh/blackbox/query/impala) | 4.5.3 通过 Metastore 使用 Iceberg 标量投影。已验证 HTTP 消息体和原始文件路径。 |
| [Polars](/zh/blackbox/query/polars) | 1.42.1 接收 DuckDB 2.0.1 从实时 DuckLake Catalog 筛选出的结果。已验证纳秒级 UTC 筛选和 HTTP 消息体。 |
| [Presto](/zh/blackbox/query/presto) | 0.300 通过 Iceberg 读取标量 span 字段和 HTTP 消息体。需要纳秒时间戳时使用 DuckDB。 |
| [Snowflake](/zh/blackbox/query/snowflake) | 提供 Catalog 链接数据库和外部 Iceberg 表的配置步骤。会话验证需要指向原始文件的 Catalog。 |
| [Spark](/zh/blackbox/query/spark) | 4.1.4 通过 DuckDB JDBC 查询完整 schema 和使用纳秒级 UTC 筛选。原生 Iceberg 行读取器可验证标量 span 字段和 HTTP 消息体。 |
| [StarRocks](/zh/blackbox/query/starrocks) | 4.2.0 使用无分区的 Iceberg 元数据投影。已验证标量 span 字段、HTTP 消息体和原始文件路径。 |
| [Trino](/zh/blackbox/query/trino) | 484 通过 Iceberg 桥接读取原始文件。已验证纳秒级 UTC 筛选、HTTP 消息体和原始文件路径。 |

如果经常按 `user.id` 或 `order.id` 等属性筛选，可以查看[列提升指南](/zh/blackbox/query/column-promotion)。
