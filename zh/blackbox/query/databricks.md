---
title: 用 Databricks 查询会话
---

# 用 Databricks 查询会话

使用 Databricks 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

将 Parquet 快照放入 Unity Catalog Volume，并为计算环境授予读取权限。替换路径中的 Catalog、Schema 和 Volume，再在 Databricks SQL 中运行查询。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM parquet.`/Volumes/catalog/schema/volume/traces.parquet`
WHERE session_id = 'session-123'
LIMIT 20;
```

如果部署已将 Iceberg 快照接入 Unity Catalog，可在同一个 SQL 编辑器中直接查询其三段式表名。

[Databricks 配置参考](https://docs.databricks.com/aws/en/query/)
