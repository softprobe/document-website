---
title: 用 Trino 查询会话
---

# 用 Trino 查询会话

用 DuckLake Connector 从 Trino 查询现有 Catalog 和数据文件。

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
