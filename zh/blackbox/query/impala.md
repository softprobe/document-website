---
title: 用 Impala 查询会话
---

# 用 Impala 查询会话

Impala 可以直接读取兼容的 Iceberg 表。Impala `4.5.3` 加载 Iceberg 表时需要转换全部列，会拒绝 Blackbox 演示表结构中的 `timestamp_ns` 和 `variant` 类型。SQL 查询即使只选择标量列，也需要加载完整的表结构。[Impala Iceberg 表结构转换](https://github.com/apache/impala/blob/4.5.3/fe/src/main/java/org/apache/impala/util/IcebergSchemaConverter.java#L71)。

对于 Blackbox 演示，使用现有的非分区 Iceberg v2 元数据，在单独的本地 HadoopTables 目录中生成八列标量投影。配置 Impala 4.5.3，使投影表能够读取原有对象路径，再将该目录注册为外部表。投影保留 trace ID、span ID、服务名称、HTTP 路径、状态码以及请求和响应正文。验证脚本将会话结果和原始快照文件路径与只读 DuckLake 查询进行比较。完整 schema 和纳秒时间戳可用 [DuckDB](./duckdb.md) 查询。[可运行的 Impala 示例](https://github.com/softprobe/blackbox/tree/01c9a736ece59a1b91a68accd567936fe5964edd/examples/iceberg#read-scalar-session-data-with-impala)

将 Impala 连接到保存兼容 Iceberg 表的 Hive Metastore。如果兼容的 HadoopTables 表尚未注册到该 Metastore，可以创建指向其现有表根路径的外部表。请授予 Impala 对原始元数据和数据文件的读取权限。[Impala Iceberg 注册](https://impala.apache.org/docs/build/html/topics/impala_iceberg.html#impala_iceberg__iceberg_create)。

```sql
CREATE EXTERNAL TABLE telemetry.traces
STORED AS ICEBERG
LOCATION 's3a://example-warehouse/telemetry/traces'
TBLPROPERTIES ('iceberg.catalog' = 'hadoop.tables',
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
