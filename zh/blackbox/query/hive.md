---
title: 用 Hive 查询会话
---

# 用 Hive 查询会话

使用 Hive 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

将快照放在 Hive 能读取的目录中，并注册为 Parquet 外部表。用 `LOCATION` 指向保存快照的目录。

```sql
CREATE EXTERNAL TABLE blackbox_traces (
  session_id STRING,
  trace_id STRING,
  span_id STRING,
  service_name STRING,
  http_response_status_code INT
)
STORED AS PARQUET
LOCATION 'hdfs:///blackbox/snapshot/';

SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox_traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Hive 配置参考](https://hive.apache.org/docs/latest/language/languagemanual-ddl/)
