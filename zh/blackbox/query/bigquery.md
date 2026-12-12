---
title: 用 BigQuery 查询会话
---

# 用 BigQuery 查询会话

使用 BigQuery 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

将快照放入与 BigQuery 数据集位置兼容的 Google Cloud Storage 存储桶中。为查询身份授予文件读取权限，然后创建外部表。

```sql
CREATE EXTERNAL TABLE `my-project.analytics.blackbox_traces`
OPTIONS (
  format = 'PARQUET',
  uris = ['gs://my-bucket/blackbox/traces.parquet']
);

SELECT trace_id, span_id, service_name, http_response_status_code
FROM `my-project.analytics.blackbox_traces`
WHERE session_id = 'session-123'
LIMIT 20;
```

[BigQuery 配置参考](https://docs.cloud.google.com/bigquery/docs/external-data-cloud-storage)
