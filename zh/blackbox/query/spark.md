---
title: 用 Spark 查询会话
---

# 用 Spark 查询会话

通过 Spark JDBC Reader 和 DuckDB 查询现有的 DuckLake Catalog。DuckDB 以只读方式读取仓库的原始文件，Spark 接收限定范围的查询结果。已在 Spark 4.1.4、DuckDB JDBC 2.0.1.0、PostgreSQL Catalog 和 S3 存储上验证此路径。

准备一份本地 SQL 初始化文件，加载扩展、配置存储只读权限，并将 [Catalog 接入为 `blackbox`](/zh/blackbox/query/duckdb#connect-to-a-postgresql-catalog)。如果文件含凭据，请仅允许当前用户读取，并确保运行本机 Spark 示例的进程可访问该文件。

将以下代码保存为 `query-session.py`，将初始化文件路径、表所属 Schema、源快照 ID、会话 ID 和 UTC 时间范围替换为工作区中的实际值。 使用以 `Z` 结尾的 UTC 时间，秒的小数部分最多保留九位。

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Blackbox session query").getOrCreate()

sql = """
SELECT trace_id, span_id, parent_span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body,
       epoch_ns(timestamp) AS timestamp_ns, filename AS source_file
FROM blackbox.telemetry.traces AT (VERSION => 57)
WHERE session_id = 'SESSION_ID'
  AND timestamp >= CAST('FROM_UTC' AS TIMESTAMP_NS)
  AND timestamp < CAST('TO_UTC' AS TIMESTAMP_NS)
"""
result = (
    spark.read.format("jdbc")
    .option("driver", "org.duckdb.DuckDBDriver")
    .option("url", "jdbc:duckdb:;session_init_sql_file=/absolute/path/read-only.sql")
    .option("query", sql)
    .option("TimeZone", "UTC")
    .load()
    .orderBy("trace_id", "span_id")
)
result.show(truncate=False)
spark.stop()
```

使用匹配的 JDBC Driver 运行示例：

```sh
spark-submit --master 'local[2]' --packages org.duckdb:duckdb_jdbc:2.0.1.0 query-session.py
```

在 DuckDB 中查询同一快照，核对 span ID 和消息体。对于已写入数据文件的行，`source_file` 列显示对应的原始仓库对象。

## 用原生 Spark 读取已发布的快照 {#read-a-published-snapshot-with-native-spark}

Spark 4.1.4 配合 Iceberg 1.12.0，可通过仅包含标量列的 Iceberg 表结构读取 trace ID、HTTP 状态码和消息体文本。请使用已发布的无分区 Iceberg 元数据快照，运行[原生 Spark 验证示例](https://github.com/softprobe/blackbox/blob/feat/rc/examples/iceberg/README.md#read-scalar-session-data-with-native-spark)。示例将已有的 manifest 交给 Spark，并使用 Parquet 行读取器。Spark 直接读取 DuckLake 的原始文件，并与 DuckDB 比较每个 span 对应的文件路径。

需要完整表结构或纳秒时间戳条件时，请使用上面的 JDBC 示例。

## 确认 Connector 兼容性

MotherDuck Spark Connector 支持写入 DuckLake。Spark 4.0.1 和 4.1.4 配合 Iceberg 1.12.0，在为 Blackbox trace 表生成查询计划时会拒绝 Iceberg 的 `timestamp_ns` 类型。可通过上述 Spark JDBC 路径读取该表。[MotherDuck Connector 支持范围](https://github.com/motherduckdb/ducklake-spark#limitations) · [Iceberg Spark 类型](https://iceberg.apache.org/docs/latest/spark-writes/)

Spark 4.3.0 提供纳秒时间戳类型预览版。Iceberg 1.12.0 已发布的 Spark Runtime 适用于 Spark 3.5、4.0 和 4.1。在 Spark 4.3 Iceberg Runtime 通过原始 Blackbox 表结构的验证前，请使用已验证的 JDBC 路径。[Spark 4.3 发布说明](https://spark.apache.org/releases/spark-release-4-3-0.html) · [Iceberg 1.12.0 支持范围](https://iceberg.apache.org/blog/apache-iceberg-1.12.0-release/)
