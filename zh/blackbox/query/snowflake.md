---
title: 用 Snowflake 查询会话
---

# 用 Snowflake 查询会话

用 Snowflake 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

为工作区的 Iceberg REST Catalog 配置 Snowflake Catalog Integration。通过 Catalog-Linked Database 接入该表，或将其注册为外部管理的 Iceberg 表。在 Worksheet 中用注册后的表名查询。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_lake.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Snowflake Iceberg 配置](https://docs.snowflake.com/en/user-guide/tables-iceberg-configure-catalog-integration-rest)
