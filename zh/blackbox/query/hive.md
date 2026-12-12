---
title: 用 Hive 查询会话
---

# 用 Hive 查询会话

Hive 可以直接读取兼容的 Iceberg 表。Hive `4.2.1` 的存储处理器在转换 Blackbox 演示表结构时会拒绝 `timestamp_ns` 字段。即使查询只选择 trace ID、状态码或消息体，也会发生此错误。[Hive Iceberg 表结构转换](https://github.com/apache/hive/blob/rel/release-4.2.1/iceberg/iceberg-catalog/src/main/java/org/apache/iceberg/hive/HiveSchemaUtil.java#L358)。

Hive 4.2.1 可以注册同一快照的标量投影。其内置的 Parquet 1.15.2 读取器在解析原始文件的 footer 时失败，关闭向量化读取后仍然如此。可使用 [DuckDB](./duckdb.md) 直接查询此 Blackbox schema。[Hive 读取器兼容性](https://github.com/softprobe/dev/issues/609)

如果兼容表已注册到 Hive Metastore，请使用其数据库名和表名。对于已有的兼容 HadoopTables 表，可以通过 Iceberg 存储处理器将 Hive 表注册到现有元数据的位置。请指定包含 Iceberg `metadata` 目录的表根路径，并授予 Hive 对原始元数据和数据文件的读取权限。[Hive 外部表注册](https://iceberg.apache.org/docs/latest/hive/#path-based-hadoop-tables)。

```sql
CREATE EXTERNAL TABLE telemetry.traces
STORED BY 'org.apache.iceberg.mr.hive.HiveIcebergStorageHandler'
LOCATION 's3a://example-warehouse/telemetry/traces'
TBLPROPERTIES ('iceberg.catalog' = 'location_based_table',
               'external.table.purge' = 'false');
```

将示例中的表名和 `session-123` 替换为实际表名和 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```
