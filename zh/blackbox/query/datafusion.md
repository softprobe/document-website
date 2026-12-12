---
title: 用 DataFusion 查询会话
---

# 用 DataFusion 查询会话

先[将 Travel OTA 会话导出为 Parquet](/zh/blackbox/query/export-parquet)。Blackbox 的 trace 表包含 `VARIANT` 列，[DataFusion DuckLake Connector](https://github.com/datafusion-contrib/datafusion-ducklake/blob/main/COMPATIBILITY.md#type-support)无法读取这种表。

在 DataFusion SQL 中替换路径，注册并查询导出的文件：

```sql
CREATE EXTERNAL TABLE travel_session
STORED AS PARQUET
LOCATION '/absolute/path/to/travel-session.parquet';

SELECT trace_id, span_id, service_name, http_request_path, http_response_status_code
FROM travel_session
ORDER BY start_ns, trace_id, span_id;
```

在 Explorer 中核对航班搜索、订座、支付及出票 span 的 trace ID 和 REST 路径。查询结果对应导出的快照。[DataFusion 外部表](https://datafusion.apache.org/user-guide/sql/ddl.html#create-external-table)
