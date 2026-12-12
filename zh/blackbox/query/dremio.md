---
title: 用 Dremio 查询会话
---

# 用 Dremio 查询会话

用 Dremio 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

在 Dremio 中将工作区的 Iceberg REST Catalog 添加为数据源。为该数据源授予 Catalog 和关联存储的读取权限，然后在 SQL 编辑器中通过该数据源查询工作区表。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Dremio Iceberg 配置](https://docs.dremio.com/current/data-sources/lakehouse-catalogs/iceberg-rest-catalog/)
