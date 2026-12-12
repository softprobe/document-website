---
title: 用 Amazon Athena 查询会话
---

# 用 Amazon Athena 查询会话

用 Amazon Athena 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

选择工作区 Iceberg 表所在的 AWS Glue Data Catalog 和数据库。为 Athena 授予 Catalog 条目和 S3 数据的读取权限，再在查询编辑器中运行。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Amazon Athena Iceberg 配置](https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg.html)
