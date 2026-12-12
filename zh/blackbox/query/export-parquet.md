---
title: 将单个会话导出为 Parquet
---

# 将单个会话导出为 Parquet

将 [Travel OTA v3.0.0 会话](/zh/blackbox/end-to-end-session-tracing)从指定快照导出为新文件，供支持 Parquet 的引擎读取。DuckLake 按快照确定可见的数据行，包括内联行和删除操作。导出包含录制的消息体，请限制文件的访问权限。

1. [将工作区 Catalog 以只读方式挂载为 `blackbox`](/zh/blackbox/query/duckdb)。
2. 从 Explorer 复制会话 ID 和 UTC 时间范围。运行 `SELECT * FROM ducklake_snapshots('blackbox') ORDER BY snapshot_id DESC LIMIT 1;` 并记录快照 ID。
3. 在下方查询中替换快照版本 `42`、工作区和会话 ID、UTC 时间边界以及文件路径。示例使用 `blackbox.main.traces`，如有不同请替换 schema。

```sql
COPY (
  SELECT workspace_id, session_id, trace_id, span_id, parent_span_id,
         service_name, span_kind, epoch_ns(timestamp) AS start_ns,
         http_request_method, http_request_path, http_response_status_code,
         http_request_body, http_response_body,
         CAST(to_json(attributes) AS VARCHAR) AS attributes_json
  FROM blackbox.main.traces AT (VERSION => 42)
  WHERE workspace_id = 'your-workspace-id'
    AND session_id = 'your-session-id'
    AND timestamp >= TIMESTAMP_NS '2026-12-12 14:00:00'
    AND timestamp < TIMESTAMP_NS '2026-12-12 15:00:00'
  ORDER BY timestamp, trace_id, span_id
) TO '/absolute/path/to/travel-session.parquet' (FORMAT PARQUET);
```

文件以 Unix epoch 纳秒保存 span 的启动时间，以 JSON 文本保存属性。消息体保留 Blackbox 已采集的内容和脱敏结果。使用 [Spark](/zh/blackbox/query/spark)、[Trino](/zh/blackbox/query/trino)或 [DataFusion](/zh/blackbox/query/datafusion)读取文件，在 Explorer 中核对各阶段的 trace ID 和 REST 路径。记录工作区、时间范围和 DuckLake 快照 ID，需要更新的数据时重新导出。[DuckLake 快照查询](https://ducklake.select/docs/stable/duckdb/usage/time_travel)
