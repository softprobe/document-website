---
title: 用 StarRocks 查询会话
---

# 用 StarRocks 查询会话

使用 StarRocks 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

为 StarRocks 授予快照存储桶的读取权限。使用 `FILES` 表函数读取 Parquet 文件，并根据部署配置 S3 凭证或 IAM 角色。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM FILES(
  "path" = "s3://my-bucket/blackbox/traces.parquet",
  "format" = "parquet"
)
WHERE session_id = 'session-123'
LIMIT 20;
```

[StarRocks 配置参考](https://docs.starrocks.io/docs/sql-reference/sql-functions/table-functions/files/)
