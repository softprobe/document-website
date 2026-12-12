---
title: 用 Presto 查询会话
---

# 用 Presto 查询会话

使用 Presto 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

配置 Presto Hive Catalog，并在其 Metastore 中将快照目录注册为 Parquet 表。示例表名为 `hive.blackbox.traces`。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM hive.blackbox.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Presto 配置参考](https://prestodb.github.io/docs/current/connector/hive.html)
