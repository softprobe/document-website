---
title: 用 Presto 查询会话
---

# 用 Presto 查询会话

Presto 0.300 可通过 Iceberg REST Catalog 的标量字段投影，从 DuckLake 原始文件读取 span ID、服务名、HTTP 状态和采集的请求与响应体。Blackbox 的完整表结构包含此版本无法映射的 `timestamp_ns`，需要按纳秒精度筛选时间时可使用 DuckDB 或 Trino。[DuckDB](/zh/blackbox/query/duckdb) · [Trino](/zh/blackbox/query/trino)

## 配置 REST Catalog

使用已保留的 DuckLake 快照所对应的无分区 Iceberg v2 元数据。在运行 Presto 的主机上启动只读标量 Catalog。它仅提供投影后的表结构，继续引用原始清单和对象路径。为 Catalog 服务和 Presto 分别配置读取所需对象的权限。[运行标量 Catalog 和会话验证脚本](https://github.com/softprobe/blackbox/tree/feat/rc/examples/iceberg#read-scalar-session-data-with-presto)

将配置保存为 `iceberg.properties`，并将 REST 地址替换为标量 Catalog 启动时输出的地址。使用兼容 S3 的对象存储时，配置 `hive.s3.endpoint` 和 `hive.s3.path-style-access`。[Presto Iceberg 配置](https://prestodb.github.io/docs/current/connector/iceberg.html#rest-catalog)

```properties
connector.name=iceberg
iceberg.catalog.type=rest
iceberg.rest.uri=http://127.0.0.1:8181
```

## 核对原始文件

将示例中的 schema、快照号和会话 ID 替换为工作区中的实际值。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code,
       http_request_body, http_response_body, "$path"
FROM iceberg.telemetry.traces FOR VERSION AS OF BIGINT '57'
WHERE session_id = '12345678-1234-1234-1234-123456789abc'
ORDER BY trace_id, span_id;
```

验证脚本对比了 Presto 和直接只读查询 DuckLake 快照 57 的结果。Travel OTA 的 71 个 span 和 14 对 HTTP 请求与响应体完全一致，`"$path"` 也与每个 span 所在的原始 Parquet 文件一致。
