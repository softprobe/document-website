---
title: 用 ClickHouse 查询会话
---

# 用 ClickHouse 查询会话

用 ClickHouse 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

用 ClickHouse 的 `DataLakeCatalog` 数据库接入提供工作区数据的 Iceberg REST Catalog，并为 ClickHouse 授予 Catalog 及存储的读取权限。示例数据库为 `blackbox_lake`，Iceberg 命名空间为 `telemetry`。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_lake.`telemetry.traces`
WHERE session_id = 'session-123'
LIMIT 20;
```

[ClickHouse Iceberg 配置](https://clickhouse.com/docs/reference/engines/database-engines/datalake)
