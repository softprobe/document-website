---
title: 用 Impala 查询会话
---

# 用 Impala 查询会话

使用 Impala 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

先将快照文件放到 HDFS，再在 Impala 中运行以下语句。从该文件推断 Schema，创建 Parquet 外部表，并将快照目录设为表的位置。

```sql
CREATE EXTERNAL TABLE blackbox_traces
LIKE PARQUET 'hdfs:///blackbox/snapshot/traces.parquet'
STORED AS PARQUET
LOCATION 'hdfs:///blackbox/snapshot/';

SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Impala 配置参考](https://impala.apache.org/docs/build/html/topics/impala_parquet.html)
