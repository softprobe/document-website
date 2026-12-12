---
title: 用 StarRocks 查询会话
---

# 用 StarRocks 查询会话

已用 StarRocks 4.2.0 直接读取 Blackbox DuckLake 原始文件，验证了 Span 的标量字段和 HTTP 消息体。请参照 [StarRocks 专用示例](https://github.com/softprobe/blackbox/tree/b8ce0bacece7450f51817873461ada87b92d65b7/examples/iceberg#read-session-payloads-with-starrocks)，发布省略时间分区转换的 Iceberg 元数据。StarRocks 无法查询演示表中的纳秒时间戳列。如需按纳秒时间范围筛选，请使用 [DuckDB](/zh/blackbox/query/duckdb)。

根据 StarRocks 示例准备 [Iceberg REST Catalog 集成](/zh/blackbox/query/iceberg)，然后创建外部 Catalog。此示例使用 OAuth 客户端凭证访问 Catalog，并使用独立的只读凭证访问 S3 兼容存储。请替换为实际的 Catalog、权限范围和存储配置。[StarRocks Iceberg Catalog 配置](https://docs.starrocks.io/docs/data_source/catalog/iceberg/)。

```sql
CREATE EXTERNAL CATALOG blackbox_iceberg PROPERTIES (
    "type" = "iceberg",
    "iceberg.catalog.type" = "rest",
    "iceberg.catalog.uri" = "https://iceberg.example.com",
    "iceberg.catalog.warehouse" = "blackbox",
    "iceberg.catalog.security" = "oauth2",
    "iceberg.catalog.oauth2.server-uri" = "https://iceberg.example.com/v1/oauth/tokens",
    "iceberg.catalog.oauth2.credential" = "<client-id:client-secret>",
    "iceberg.catalog.oauth2.scope" = "<read-only-namespace-scope>",
    "iceberg.catalog.vended-credentials-enabled" = "false",
    "aws.s3.endpoint" = "https://s3.example.com",
    "aws.s3.region" = "us-east-1",
    "aws.s3.enable_ssl" = "true",
    "aws.s3.enable_path_style_access" = "true",
    "aws.s3.access_key" = "<access-key-id>",
    "aws.s3.secret_key" = "<secret-access-key>"
);
```

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body,
       `_file` AS data_file
FROM blackbox_iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

`data_file` 表示该 Span 所在的 DuckLake 原始 Parquet 文件。使用 StarRocks 示例中的验证脚本，与 DuckDB 对比同一快照中的完整会话。[StarRocks Iceberg 元数据列](https://docs.starrocks.io/docs/data_source/catalog/iceberg/iceberg_meta_table/)。
