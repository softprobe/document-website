---
title: 用 ClickHouse 查询会话
---

# 用 ClickHouse 查询会话

使用 ClickHouse 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

为 ClickHouse 授予 S3 快照的读取权限，在查询中使用 `s3` 表函数。将示例 URL 换成对象的实际地址，并在 ClickHouse 中配置 S3 凭证。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM s3('https://my-bucket.s3.amazonaws.com/blackbox/traces.parquet', 'Parquet')
WHERE session_id = 'session-123'
LIMIT 20;
```

对于已发布的 Iceberg 快照，请使用与存储后端匹配的 ClickHouse Iceberg 读取方式。[ClickHouse Iceberg 表函数](https://clickhouse.com/docs/sql-reference/table-functions/iceberg)

[ClickHouse 配置参考](https://clickhouse.com/docs/reference/functions/table-functions/s3)
