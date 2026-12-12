---
title: 用 Presto 查询会话
---

# 用 Presto 查询会话

用 Presto 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

将 Presto 的 Iceberg Connector 连接到提供工作区表的 Catalog。如果使用 REST 端点，将 Catalog 类型设为 REST 并配置 `iceberg.rest.uri`。示例中的 Presto Catalog 名为 `iceberg`。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Presto Iceberg 配置](https://prestodb.github.io/docs/current/connector/iceberg.html#rest-catalog)
