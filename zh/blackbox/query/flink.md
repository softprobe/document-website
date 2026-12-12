---
title: 用 Flink 查询会话
---

# 用 Flink 查询会话

使用 Flink 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

在 Flink SQL Client 中让运行时可以加载文件系统 Connector 和 Parquet 格式。将文件 URI 换成所有 Flink Worker 都能读取的路径。文件系统数据源默认以有界方式读取快照。

```sql
CREATE TABLE blackbox_traces (
  session_id STRING,
  trace_id STRING,
  span_id STRING,
  service_name STRING,
  http_response_status_code INT
) WITH (
  'connector' = 'filesystem',
  'path' = 'file:///path/to/traces.parquet',
  'format' = 'parquet'
);

SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Flink 配置参考](https://nightlies.apache.org/flink/flink-docs-stable/docs/connectors/table/formats/parquet/)
