---
title: 用 Spark 查询会话
---

# 用 Spark 查询会话

使用[限定范围的 Travel OTA 会话导出](/zh/blackbox/query/export-parquet)，在 Spark 中读取录制的 span。[MotherDuck DuckLake Spark Connector](https://github.com/motherduckdb/ducklake-spark#limitations)目前仅支持写入。

确保 Spark driver 和 executor 均能访问导出的 `travel-session.parquet`。在 Spark SQL 中替换文件路径后运行：

```sql
SELECT trace_id, span_id, service_name, http_request_path, http_response_status_code
FROM parquet.`/absolute/path/to/travel-session.parquet`
ORDER BY start_ns, trace_id, span_id;
```

在 Explorer 中核对航班搜索、订座、支付及出票 span 的 trace ID 和 REST 路径。需要查询更新的数据时重新导出。[Spark Parquet 文件](https://spark.apache.org/docs/latest/sql-data-sources-parquet.html)

如果工作区通过兼容的 [Iceberg Catalog](/zh/blackbox/query/iceberg)发布表，可[配置 Spark 连接 Catalog](https://iceberg.apache.org/docs/latest/spark-configuration/)，再按会话 ID 查询注册的 trace 表。
