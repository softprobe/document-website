---
title: 用 Amazon Athena 查询会话
---

# 用 Amazon Athena 查询会话

Athena 通过 AWS Glue 原位查询兼容的 Iceberg v2 表。Blackbox 的 `traces` 表使用 Iceberg v3 类型 `timestamp_ns` 和 `variant`。使用 [DuckDB](/zh/blackbox/query/duckdb) 原位查询 Blackbox 源表。[Athena Iceberg 限制](https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg.html#querying-iceberg-considerations-and-limitations)

如果已有兼容的 v2 表，请选择注册该表的 AWS Glue 数据库。为 Athena 授予目录条目和原始 S3 对象的读取权限，然后在 Athena 查询编辑器中运行。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Amazon Athena Iceberg 配置](https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg.html)
