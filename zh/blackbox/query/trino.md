---
title: 用 Trino 查询会话
---

# 用 Trino 查询会话

使用 Trino 的 Iceberg Connector 和[兼容的 Iceberg Catalog](/zh/blackbox/query/iceberg) 原位查询 DuckLake 仓库的原始文件，无需复制仓库数据。已验证的配置使用 Trino 484 和[带补丁的 DuckIceLake v2 示例](https://github.com/softprobe/blackbox/tree/dd9a0d560fcacfda4c445020fe47492053fb2786/examples/iceberg)，连接现有的 PostgreSQL DuckLake Catalog 和 S3 仓库。为桥接服务配置 [Trino Iceberg Connector](https://trino.io/docs/484/connector/iceberg.html)，并授予查询引擎对仓库路径的只读权限。

使用 Trino 配置的 Catalog 和命名空间，先查询桥接服务为该表发布的源快照。

```sql
SELECT value AS ducklake_snapshot
FROM iceberg.telemetry."traces$properties"
WHERE key = 'ducklake.snapshot-id';
```

在会话查询中，将 `57` 换成返回的快照 ID，并填写 Explorer 中的会话 ID 和 UTC 时间范围。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code,
       http_request_body, http_response_body, "$path" AS source_file,
       CAST("timestamp" AS varchar) AS recorded_at
FROM iceberg.telemetry.traces FOR VERSION AS OF BIGINT '57'
WHERE session_id = 'SESSION_ID'
  AND "timestamp" >= TIMESTAMP '2026-12-12 06:12:36.872593000'
  AND "timestamp" < TIMESTAMP '2026-12-12 06:12:48.167631000'
ORDER BY trace_id, span_id;
```

按 [Iceberg 指南](/zh/blackbox/query/iceberg) 中的方法，用源快照的 `ducklake_list_files` 核对每个 `source_file`。在 DuckDB 中应用相同的 UTC 时间范围，核对 span ID、采集时间、HTTP 状态和请求体与响应体。

## 确认原生 DuckLake Connector 兼容性

使用原生 Connector 前，请先验证 Catalog 版本和表结构。Trino DuckLake 0.5.4 常规版本无法打开 Blackbox 的 DuckLake 1.1 Catalog。其 1.1 实验性只读构建可以列出表，但读取 span 时因所用视图无法访问元数据页快照而失败。上述 Iceberg 路径已在同一个仓库上验证。[Trino DuckLake 实验构建支持范围](https://github.com/brikk/trino-ducklake/blob/v0.5.4/dev-docs/CATALOG-CANDIDATE.md)
