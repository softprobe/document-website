---
title: 用 Trino 查询会话
---

# 用 Trino 查询会话

通过兼容的 Catalog 查询仓库数据，或者读取 [Travel OTA 会话的 Parquet 导出](/zh/blackbox/query/export-parquet)。

选择支持你的 Trino 版本、DuckLake Catalog 版本和表 Schema 的 DuckLake Connector。为工作区配置 Catalog 连接和存储访问权限，并在查询中使用 Trino 配置中的 Catalog 名称。

将 `ducklake.main.traces` 换成工作区中已注册的表名，将 `session-123` 换成 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM ducklake.main.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Trino DuckLake Connector 配置](https://ducklake.select/docs/stable/#list-of-ducklake-clients)

如果工作区已经[通过 Iceberg 提供表](/zh/blackbox/query/iceberg)，可以[配置 Trino 的 Iceberg Catalog](https://trino.io/docs/current/connector/iceberg.html)，并在同一查询中使用对应的 Catalog 和命名空间。

## 读取 Parquet 导出

将导出文件放入 Trino 集群可访问的存储位置。在 Hive Catalog 中，以导出文件的列注册外部 Parquet 表。为此次导出使用单独的目录，使查询只扫描该文件。[Trino Hive Connector](https://trino.io/docs/current/connector/hive.html)

```sql
SELECT trace_id, span_id, service_name, http_request_path, http_response_status_code
FROM hive.telemetry.travel_session
ORDER BY start_ns, trace_id, span_id;
```

在 Explorer 中核对各阶段的 trace ID 和 REST 路径。如需更新的数据，请重新导出并注册新文件。
