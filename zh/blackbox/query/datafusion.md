---
title: 用 DataFusion 查询会话
---

# 用 DataFusion 查询会话

用 DuckLake Connector 从 DataFusion 查询现有 Catalog 和数据文件。

在 Rust DataFusion 应用中为工作区的 DuckLake Catalog 创建元数据 Provider。对于远程仓库，在运行时注册对象存储。将 Provider 作为 `DuckLakeCatalog` 注册到 `SessionContext` 后，即可查询该 Catalog。

将 `ducklake.main.traces` 换成工作区中已注册的表名，将 `session-123` 换成 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM ducklake.main.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[DataFusion DuckLake Connector 配置](https://github.com/datafusion-contrib/datafusion-ducklake#reading-a-catalog)
