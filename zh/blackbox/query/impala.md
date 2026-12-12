---
title: 用 Impala 查询会话
---

# 用 Impala 查询会话

用 Impala 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

将 Impala 连接到已注册工作区 Iceberg 表的 Hive Metastore。表已注册时，直接用数据库名和表名查询。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Impala Iceberg 配置](https://impala.apache.org/docs/build/html/topics/impala_iceberg.html)
