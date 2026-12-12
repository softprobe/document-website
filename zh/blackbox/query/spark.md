---
title: 用 Spark 查询会话
---

# 用 Spark 查询会话

使用 Spark 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

在 Spark SQL 中运行查询。Spark Driver 和 Worker 都需要读取快照路径。将示例路径换成共享文件系统或对象存储中的实际路径。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM parquet.`/path/to/traces.parquet`
WHERE session_id = 'session-123'
LIMIT 20;
```

对于 Iceberg 表快照，在 Spark 中配置 Iceberg Catalog，再查询已注册的 `catalog.schema.traces` 表。

[Spark 配置参考](https://spark.apache.org/docs/latest/sql-data-sources-parquet.html)
