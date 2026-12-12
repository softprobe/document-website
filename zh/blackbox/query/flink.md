---
title: 用 Flink 查询会话
---

# 用 Flink 查询会话

通过 Iceberg REST Catalog，使用 Flink 批处理 SQL 直接查询 Blackbox 仓库中原有的 Parquet 文件。[配置 Iceberg Catalog 集成](/zh/blackbox/query/iceberg)。

此示例已用 Flink `2.3.1`、适用于 Flink `2.3` 的 Iceberg Flink Runtime `1.12.0`、Iceberg AWS Bundle `1.12.0` 和 Hadoop 客户端 `3.4.3` 验证。Flink 将 span 时间戳读取为 `TIMESTAMP(9)`。请选择以纳秒为单位编码该列边界值的 Iceberg Catalog。[带补丁的 DuckIceLake v2 示例](https://github.com/softprobe/blackbox/tree/dd9a0d560fcacfda4c445020fe47492053fb2786/examples/iceberg)会发布纳秒边界值，并保留原始仓库路径。[Flink Iceberg 配置](https://iceberg.apache.org/docs/latest/flink-configuration/)。

在 Flink 中加载连接器和存储依赖。打开 SQL Client，将 Catalog、OAuth 和 S3 只读凭证替换为实际配置。

```sql
SET 'execution.runtime-mode' = 'batch';
SET 'table.local-time-zone' = 'UTC';

CREATE CATALOG iceberg WITH (
    'type' = 'iceberg',
    'catalog-type' = 'rest',
    'uri' = 'https://iceberg.example.com',
    'warehouse' = 'blackbox',
    'rest.auth.type' = 'oauth2',
    'oauth2-server-uri' = 'https://iceberg.example.com/v1/oauth/tokens',
    'credential' = 'client-id:client-secret',
    'scope' = '<read-only-namespace-scope>',
    'io-impl' = 'org.apache.iceberg.aws.s3.S3FileIO',
    'client.region' = 'us-east-1',
    's3.endpoint' = 'https://s3.example.com',
    's3.access-key-id' = '<access-key-id>',
    's3.secret-access-key' = '<secret-access-key>',
    's3.path-style-access' = 'true'
);
```

将 `telemetry.traces`、`session-123` 和 UTC 时间范围替换为实际表名，以及从 Explorer 获取的行程会话 ID 和时间范围。检查搜索、预订、订单查询、付款并出票对应的 span 和已采集的请求体与响应体。

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
  AND `timestamp` >= TIMESTAMP '2026-12-12 06:12:36.872593'
  AND `timestamp` < TIMESTAMP '2026-12-12 06:12:48.167631'
ORDER BY `timestamp`, trace_id, span_id;
```
