---
title: 用 Dremio 查询会话
---

# 用 Dremio 查询会话

Dremio Software Enterprise 提供 Iceberg REST Catalog 数据源。请通过 [Iceberg Catalog 集成](/zh/blackbox/query/iceberg)发布与所用 Dremio 版本兼容的元数据。Blackbox 演示 Catalog 目前声明使用 Iceberg v2，却包含属于 Iceberg v3 的 `timestamp_ns` 和 `variant` 类型。此数据源和表结构的组合尚未在 Dremio 中验证。[Iceberg 类型规范](https://iceberg.apache.org/spec/#version-3-extended-types-and-capabilities)。

添加名为 `blackbox_iceberg` 的 **Iceberg REST Catalog** 数据源，并在 **General** 中填写 Catalog 端点。如果 Catalog 发放临时存储凭证，请启用 **Use vended credentials**。使用独立的 Amazon S3 只读凭证时，关闭此选项，在 **Catalog Properties** 中将 `fs.s3a.aws.credentials.provider` 设为 `org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider`，并在 **Catalog Credentials** 中填写 `fs.s3a.access.key` 和 `fs.s3a.secret.key`。根据部署要求填写 `warehouse`、`scope` 和 `credential`。[Dremio Iceberg REST 配置](https://docs.dremio.com/current/data-sources/lakehouse-catalogs/iceberg-rest-catalog/)。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM blackbox_iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```
