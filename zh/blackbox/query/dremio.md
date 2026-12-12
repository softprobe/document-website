---
title: 用 Dremio 查询会话
---

# 用 Dremio 查询会话

使用 Dremio 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

添加名为 `blackbox_s3` 的只读对象存储数据源。在数据源中将快照文件设置为 Parquet 格式，然后在 SQL 编辑器中查询数据集。将数据源、存储桶和路径替换为你的配置。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_s3."my-bucket"."blackbox"."traces.parquet"
WHERE session_id = 'session-123'
LIMIT 20;
```

[Dremio 配置参考](https://docs.dremio.com/current/data-sources/object/s3/)
