---
title: 用 StarRocks 查询会话
---

# 用 StarRocks 查询会话

StarRocks 可以直接读取兼容的 Iceberg 表。StarRocks `4.1.9` 的连接器会将 Blackbox 演示表中的纳秒时间戳类型 `timestamp_ns` 映射为未知类型。下方查询只选择标量字段，仍需在该表上验证。[StarRocks Iceberg 类型映射](https://github.com/StarRocks/starrocks/blob/4.1.9/fe/fe-core/src/main/java/com/starrocks/connector/ColumnTypeConverter.java#L732)。

通过工作区的 [Iceberg REST Catalog 集成](/zh/blackbox/query/iceberg)创建外部 Catalog。此示例使用 OAuth 客户端凭证访问 Catalog，并使用独立的只读凭证访问 S3 兼容存储。请替换为实际的 Catalog、权限范围和存储配置。[StarRocks Iceberg Catalog 配置](https://docs.starrocks.io/docs/data_source/catalog/iceberg/)。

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
    "aws.s3.enable_ssl" = "true",
    "aws.s3.enable_path_style_access" = "true",
    "aws.s3.access_key" = "<access-key-id>",
    "aws.s3.secret_key" = "<secret-access-key>"
);
```

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM blackbox_iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```
