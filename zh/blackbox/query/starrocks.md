---
title: 用 StarRocks 查询会话
---

# 用 StarRocks 查询会话

用 StarRocks 直接查询工作区的 Iceberg 表。先通过 [Iceberg Catalog 集成](/zh/blackbox/#query-your-sessions)接入 Blackbox 表。

创建指向工作区 Catalog 的 StarRocks Iceberg 外部 Catalog。使用 Iceberg REST 时，将 `iceberg.catalog.type` 设为 `rest`，并使用部署提供的 Catalog 端点。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[StarRocks Iceberg 配置](https://docs.starrocks.io/docs/data_source/catalog/iceberg)
