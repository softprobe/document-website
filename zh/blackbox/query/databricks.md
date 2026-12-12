---
title: 用 Databricks 查询会话
---

# 用 Databricks 查询会话

用 Databricks 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

用 Lakehouse Federation 将工作区的 Iceberg 表接入 Unity Catalog。为 AWS Glue 等支持的数据源创建 Foreign Catalog，并为 SQL Warehouse 授予读取表存储的权限。在 Databricks SQL 中运行查询。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_lake.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Databricks Iceberg 配置](https://docs.databricks.com/aws/en/tables/foreign)
