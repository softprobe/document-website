---
title: 用 Flink 查询会话
---

# 用 Flink 查询会话

用 Flink 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

在 Flink SQL Client 中加载与 Flink 版本匹配的 Iceberg Runtime。配置指向工作区表的 Iceberg Catalog，再以批处理模式查询已注册的表。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Flink Iceberg 配置](https://iceberg.apache.org/docs/latest/flink-configuration/)
