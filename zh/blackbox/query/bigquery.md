---
title: 用 BigQuery 查询会话
---

# 用 BigQuery 查询会话

用 BigQuery 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

在 BigQuery 中通过 Lakehouse Runtime Catalog 查询工作区的 Iceberg 表。如果 Cloud Storage 上已有 Iceberg 元数据文件，也可以用其 URI 创建 Iceberg 外部表。注册后，查询对应的 BigQuery 表。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM `my-project.analytics.traces`
WHERE session_id = 'session-123'
LIMIT 20;
```

[BigQuery Iceberg 配置](https://docs.cloud.google.com/bigquery/docs/iceberg-external-tables)
