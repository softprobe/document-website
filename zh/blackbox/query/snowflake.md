---
title: 用 Snowflake 查询会话
---

# 用 Snowflake 查询会话

使用指向原始 DuckLake 文件的现有 Iceberg Catalog 或 Iceberg 元数据 JSON。Snowflake 支持 Iceberg v3 的纳秒时间戳和 `VARIANT`。Blackbox 演示数据的托管引擎对照验证仍在进行。已验证的演示查询可[通过 DuckDB 直接读取 DuckLake](/zh/blackbox/query/duckdb)。 [Snowflake Iceberg v3 支持](https://docs.snowflake.com/en/user-guide/tables-iceberg-v3-specification-support)

如果使用兼容的 Iceberg REST Catalog，可以使用已有的 Catalog-Linked Database。对于发布为 Iceberg 文件的固定快照，配置对象存储文件的 Catalog Integration，并将 External Volume 的 `ALLOW_WRITES` 设为 `FALSE`。用相对于该卷的快照元数据 JSON 路径设置 `METADATA_FILE_PATH`。元数据和清单应继续指向原始 Parquet 对象。 [Catalog-Linked Database](https://docs.snowflake.com/en/user-guide/tables-iceberg-catalog-linked-database) · [只读外部卷](https://docs.snowflake.com/en/sql-reference/sql/create-external-volume) · [注册现有 Iceberg 文件](https://docs.snowflake.com/en/sql-reference/sql/create-iceberg-table-iceberg-files)

```sql
CREATE ICEBERG TABLE blackbox_lake.telemetry.traces
  EXTERNAL_VOLUME = 'BLACKBOX_READ_ONLY'
  CATALOG = 'BLACKBOX_METADATA'
  METADATA_FILE_PATH = 'telemetry/traces/metadata/v57.metadata.json';
```

在 Worksheet 中将示例表名、会话 ID 和 UTC 时间范围替换为 Explorer 中的实际值。检查已注册的 Iceberg 文件，并将文件路径与 DuckLake 快照核对。 [Snowflake 文件清单](https://docs.snowflake.com/en/sql-reference/functions/iceberg_table_files)

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM blackbox_lake.telemetry.traces
WHERE session_id = 'session-123'
  AND timestamp >= TO_TIMESTAMP_NTZ('2026-12-12 06:12:00')
  AND timestamp < TO_TIMESTAMP_NTZ('2026-12-12 06:15:00')
ORDER BY timestamp, trace_id, span_id;
```
