---
title: 用 Snowflake 查询会话
---

# 用 Snowflake 查询会话

使用 Snowflake 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

创建名为 `BLACKBOX_STAGE` 的 Snowflake 外部 Stage，使其可以读取快照，并将文件格式设为 Parquet。在 Worksheet 中运行查询。

```sql
SELECT $1:trace_id::STRING AS trace_id,
       $1:span_id::STRING AS span_id,
       $1:service_name::STRING AS service_name,
       $1:http_response_status_code::INTEGER AS http_response_status_code
FROM @BLACKBOX_STAGE/traces.parquet
WHERE $1:session_id::STRING = 'session-123'
LIMIT 20;
```

如果需要反复查询同一张具名 SQL 表，可以配置外部表或 Iceberg 表。

[Snowflake 配置参考](https://docs.snowflake.com/en/user-guide/querying-stage)
