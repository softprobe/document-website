---
title: 用 Trino 查询会话
---

# 用 Trino 查询会话

通过[兼容的 Iceberg Catalog](/zh/blackbox/query/iceberg) 读取 DuckLake 仓库的原始文件。已验证的配置使用 Trino 484 和 DuckIceLake，连接现有的 PostgreSQL DuckLake Catalog 和 S3 仓库。为桥接服务配置 [Trino Iceberg Connector](https://trino.io/docs/484/connector/iceberg.html)，并授予查询引擎对仓库路径的只读权限。

在查询中使用 Trino 配置的 Catalog 和命名空间，以及 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code, timestamp,
       http_request_body, http_response_body, "$path" AS source_file
FROM iceberg.telemetry.traces
WHERE session_id = 'SESSION_ID'
ORDER BY trace_id, span_id;
```

按 [Iceberg 指南](/zh/blackbox/query/iceberg) 中的方法，用源快照的 `ducklake_list_files` 核对每个 `source_file`。参考配置中的桥接版本可按会话 ID 查询。在与 DuckDB 比对时，按 UTC 时间范围筛选返回的时间戳。

## 确认原生 DuckLake Connector 兼容性

使用原生 Connector 前，请先验证 Catalog 版本和表结构。Trino DuckLake 0.5.4 常规版本无法打开 Blackbox 的 DuckLake 1.1 Catalog。其 1.1 实验性只读构建可以列出表，但读取 span 时因所用视图无法访问元数据页快照而失败。上述 Iceberg 路径已在同一个仓库上验证。[Trino DuckLake 实验构建支持范围](https://github.com/brikk/trino-ducklake/blob/v0.5.4/dev-docs/CATALOG-CANDIDATE.md)
