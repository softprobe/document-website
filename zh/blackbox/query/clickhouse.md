---
title: 用 ClickHouse 查询会话
---

# 用 ClickHouse 查询会话

通过 Iceberg REST Catalog，使用 ClickHouse 直接查询 Blackbox 仓库中原有的 Parquet 文件。[配置 Iceberg Catalog 集成](/zh/blackbox/query/iceberg)。

此示例使用 ClickHouse `26.11.17.11` 在[带补丁的 DuckIceLake v2 示例](https://github.com/softprobe/blackbox/tree/dd9a0d560fcacfda4c445020fe47492053fb2786/examples/iceberg)上验证，采用默认剪枝设置。Catalog 必须发布完整的分区规范和准确的纳秒边界值。[Iceberg 分区规范](https://iceberg.apache.org/spec/#partition-specs)

示例使用 OAuth 客户端和独立的 S3 兼容存储只读凭证。请替换 Catalog URL、仓库、令牌 URL、命名空间权限范围和存储配置。此 ClickHouse 版本执行 `CREATE DATABASE` 前需启用 `allow_database_iceberg`。[ClickHouse Iceberg 配置](https://clickhouse.com/docs/reference/engines/database-engines/datalake)。

```sql
SET allow_database_iceberg = 1;

CREATE DATABASE blackbox_lake
ENGINE = DataLakeCatalog('https://iceberg.example.com')
SETTINGS catalog_type = 'rest',
         warehouse = 'blackbox',
         oauth_server_uri = 'https://iceberg.example.com/v1/oauth/tokens',
         catalog_credential = 'client-id:client-secret',
         auth_scope = '<read-only-namespace-scope>',
         vended_credentials = 0,
         storage_endpoint = 'https://s3.example.com',
         region = 'us-east-1',
         aws_access_key_id = '<access-key-id>',
         aws_secret_access_key = '<secret-access-key>';
```

将 `telemetry.traces`、`session-123` 和 UTC 时间范围替换为实际表名，以及从 Explorer 获取的行程会话 ID 和时间范围。`_path` 显示每个 span 所在的原始仓库文件。检查搜索、预订、订单查询、付款并出票对应的 span 和已采集的请求体与响应体。

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body,
       _path AS data_file
FROM blackbox_lake.`telemetry.traces`
WHERE session_id = 'session-123'
  AND timestamp >= toDateTime64('2026-12-12 06:12:36.872593', 9, 'UTC')
  AND timestamp < toDateTime64('2026-12-12 06:12:48.167631', 9, 'UTC')
ORDER BY timestamp, trace_id, span_id;
```
