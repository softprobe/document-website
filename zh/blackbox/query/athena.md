---
title: 用 Amazon Athena 查询会话
---

# 用 Amazon Athena 查询会话

使用 Amazon Athena 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

将 Parquet 快照放到独立的 S3 前缀下，并为 Athena 授予读取权限。在 Athena 查询编辑器中为数据库创建外部表，再查询会话。

```sql
CREATE EXTERNAL TABLE blackbox_traces (
  session_id string,
  trace_id string,
  span_id string,
  service_name string,
  http_response_status_code int
)
STORED AS PARQUET
LOCATION 's3://my-bucket/blackbox/snapshot/';

SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_traces
WHERE session_id = 'session-123'
LIMIT 20;
```

对于发布到 AWS Glue Data Catalog 的 Iceberg 表快照，在 Athena 中查询已注册的表。[在 Athena 中查询 Iceberg 表](https://docs.aws.amazon.com/athena/latest/ug/querying-iceberg.html)

[Amazon Athena 配置参考](https://docs.aws.amazon.com/athena/latest/ug/parquet-serde.html)
