---
title: 用 Presto 查询会话
---

# 用 Presto 查询会话

通过兼容的 Catalog，使用 Presto Iceberg Connector 直接读取工作区中的现有文件。先配置实时 Catalog 集成。[Iceberg Catalog 集成](/zh/blackbox/query/iceberg)

Presto 0.300 可以读取 Travel OTA 验证环境的快照元数据。由于 Connector 无法映射源表中的 `timestamp_ns` 列，会话查询无法生成执行计划。测试使用的 DuckIceLake 版本还会在 Presto 查找不存在的视图时返回命名空间错误。查询这个演示工作区时，可直接使用 DuckLake，或通过 Trino 的 Iceberg Connector 查询。[DuckDB](/zh/blackbox/query/duckdb) · [Trino](/zh/blackbox/query/trino)

## 配置兼容的 REST Catalog

填写 Catalog 端点和仓库名称。为 Presto 配置元数据及其引用的对象路径的读取权限。本例将配置保存为 `iceberg.properties`。

```properties
connector.name=iceberg
iceberg.catalog.type=rest
iceberg.rest.uri=https://catalog.example.com
iceberg.catalog.warehouse=blackbox
```

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code,
       http_request_body, http_response_body
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Presto Iceberg 配置](https://prestodb.github.io/docs/current/connector/iceberg.html#rest-catalog)
