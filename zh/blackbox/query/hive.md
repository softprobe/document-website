---
title: 用 Hive 查询会话
---

# 用 Hive 查询会话

用 Hive 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

使用 Hive 的 Iceberg Storage Handler 接入已注册工作区表的 Metastore。如果使用独立的 Iceberg Catalog，先通过 Hive 的 Iceberg Catalog 配置连接它，再查询表。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Hive Iceberg 配置](https://iceberg.apache.org/docs/latest/hive/)
