---
title: 用 Hive 查询会话
---

# 用 Hive 查询会话

Hive 4.2.1 在使用标量 Iceberg 表结构、并优先加载 Parquet Java 1.18.2 时，可直接查询 Blackbox 原始文件。Hive 内置读取器解析原始 Parquet footer 时失败。Hive Iceberg 存储处理器也无法接受完整表结构中的 `timestamp_ns` 列。需要按纳秒精度筛选时间时可使用 DuckDB 或 Trino。[DuckDB](./duckdb.md) · [Trino](./trino.md)

## 注册原始文件

从已有无分区 Iceberg v2 快照生成 HadoopTables 标量元数据，继续引用原始清单和对象。经过验证的 Docker 示例会优先加载已发布的 Parquet 读取器。为 Hive 配置读取原始对象和本地投影元数据的权限。[运行 Hive 示例](https://github.com/softprobe/blackbox/tree/feat/rc/examples/iceberg#read-scalar-session-data-with-hive)

在 Hive 中，表位置应包含投影元数据的 `metadata` 目录。在本地运行 HiveServer2 时，使用非向量化读取和本地 MapReduce。

```sql
SET hive.vectorized.execution.enabled=false;
SET hive.execution.engine=mr;
SET mapreduce.framework.name=local;
SET hive.exec.mode.local.auto=true;

CREATE EXTERNAL TABLE telemetry.traces
STORED BY 'org.apache.iceberg.mr.hive.HiveIcebergStorageHandler'
LOCATION 'file:///tmp/hive-traces'
TBLPROPERTIES ('iceberg.catalog' = 'location_based_table',
               'external.table.purge' = 'false');
```

## 验证会话

将表名和会话 ID 替换为工作区中的实际值。

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM telemetry.traces
WHERE session_id = '12345678-1234-1234-1234-123456789abc'
ORDER BY trace_id, span_id;

SELECT file_path FROM telemetry.traces.files;
```

在源快照 57 上，验证脚本与直接只读查询 DuckLake 的结果一致，共匹配 71 个 Travel OTA span 和 14 对 HTTP 请求与响应体。Hive 的 Iceberg 文件元数据表与源快照的六个原始文件路径完全一致。
