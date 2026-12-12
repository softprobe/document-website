---
title: 用 Spark 查询会话
---

# 用 Spark 查询会话

用 DuckLake Connector 从 Spark 查询现有 Catalog 和数据文件。

在 Spark 3.x 中安装 MotherDuck DuckLake Connector，用 `com.motherduck.spark.catalog.DuckLakeCatalog` 连接工作区 Catalog。自托管环境请使用 PostgreSQL 配置，并为 Spark 授予仓库读取权限。选择与 Spark 和 Scala 版本匹配的 Connector。

将 `ducklake.main.traces` 换成工作区中已注册的表名，将 `session-123` 换成 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM ducklake.main.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Spark DuckLake Connector 配置](https://github.com/motherduckdb/ducklake-spark#postgres-ducklake-catalog)

如果工作区已经[通过 Iceberg 提供表](/zh/blackbox/query/iceberg)，可以[配置 Spark 的 Iceberg Catalog](https://iceberg.apache.org/docs/latest/spark-configuration/)，并在同一查询中使用对应的 Catalog 和命名空间。
