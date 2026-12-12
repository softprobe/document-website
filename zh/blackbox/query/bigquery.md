---
title: 用 BigQuery 查询会话
---

# 用 BigQuery 查询会话

BigQuery 的 Iceberg 外部表不支持纳秒时间戳和 `variant`，Iceberg v3 预览版也有此限制。Blackbox 的 `traces` 表使用这两种类型。使用 [DuckDB](/zh/blackbox/query/duckdb) 原位查询 Blackbox 源表。[BigQuery Iceberg 限制](https://docs.cloud.google.com/bigquery/docs/iceberg-external-tables#limitations)

如果已有兼容的 Iceberg 表，请使用 BigQuery 中的 Lakehouse Runtime Catalog。如果表的元数据已存放在 Cloud Storage，也可以用元数据 URI 注册外部表。两种方式都读取表的现有存储。

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM `my-project.analytics.traces`
WHERE session_id = 'session-123'
LIMIT 20;
```

[BigQuery Iceberg 配置](https://docs.cloud.google.com/bigquery/docs/iceberg-external-tables)
