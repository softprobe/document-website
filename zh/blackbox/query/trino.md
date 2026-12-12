---
title: 用 Trino 查询会话
---

# 用 Trino 查询会话

可以通过已发布的 Iceberg 快照查询 Catalog，或[准备 Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)后查询文件。将 `session-123` 换成已采集的会话 ID。

对于 Iceberg 快照，将 Trino 的 Iceberg Connector 指向快照发布到的 Catalog。示例中 Trino Catalog 名为 `iceberg`，命名空间为 `blackbox`。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM iceberg.blackbox.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

对于 Parquet 文件，在能读取文件的 Trino Hive Catalog 中，将快照目录注册为 Parquet 外部表，再用相同条件查询。[Trino Hive Connector](https://trino.io/docs/current/connector/hive.html)

[Trino 配置参考](https://trino.io/docs/current/connector/iceberg.html)
