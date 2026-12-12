---
title: 通过 Iceberg 接入 Blackbox 表
---

# 通过 Iceberg 接入 Blackbox 表

将 Iceberg 引擎连接到提供 Blackbox 表的 Catalog。兼容的 Catalog 桥接将 DuckLake 快照转换成 Iceberg 元数据，并指向仓库中已有的 Parquet 文件。引擎直接读取这些文件，源表仍由 DuckLake 管理。[Iceberg REST Catalog 规范](https://iceberg.apache.org/rest-catalog-spec/)

请确认桥接服务和引擎支持源快照及表特性，并为查询引擎提供现有仓库路径的只读访问权限。

## 连接 Catalog

1. 确认工作区的 DuckLake Catalog、元数据 Schema 和仓库路径。先接入一个工作区，并为引擎授予仅读取该工作区的表与文件的权限。
2. 选择支持 DuckLake 版本、表功能和引擎所需 Catalog 协议的集成。[DuckIceLake](https://github.com/KellerKev/duckicelake) 是一种可独立部署的 REST 桥接，适用于以 PostgreSQL 为 Catalog 的 DuckLake。配置桥接以提供工作区的表，让元数据与 DuckLake 的提交和保留策略保持同步。也可以接入已提供这些表的 Iceberg Catalog。
3. 打开[对应引擎的接入指南](/zh/blackbox/query/#query-engines)，配置 Catalog 连接和要读取的命名空间及表。使用 Iceberg REST 集成时，填写桥接的 URL 和凭证。

对于连接 PostgreSQL 和 S3 的 Trino 与 ClickHouse，请参考[带补丁的 DuckIceLake v2 示例](https://github.com/softprobe/blackbox/tree/dd9a0d560fcacfda4c445020fe47492053fb2786/examples/iceberg)。通过 Iceberg 查询最新快照前，请将 DuckLake 内联变更刷新到 Parquet。需要行级可见性的快照可使用 DuckLake SQL 直接查询。

## 验证会话和数据文件

选择一个 span 已写入 Parquet 的会话。在 [Trino](/zh/blackbox/query/trino) 中，通过已配置的 Iceberg Catalog 运行此查询。将 Catalog、命名空间和会话 ID 换成实际值。`data_file` 列显示 Trino 为每个 span 读取的 Parquet 文件。[Trino Iceberg 元数据列](https://trino.io/docs/current/connector/iceberg.html#metadata-columns)

```sql
SELECT trace_id, span_id, "$path" AS data_file
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

在 [DuckDB](/zh/blackbox/query/duckdb) 中连接工作区的 DuckLake Catalog，使用 Iceberg 表所对应的 DuckLake 快照，并填入 Trino 返回的路径。示例中的 Catalog 别名为 `blackbox`，表的 Schema 为 `main`。如需核对已发布的快照，可用 `snapshot_version => <id>` 指定对应的 DuckLake 快照 ID。[DuckLake 文件元数据](https://www.ducklake.select/docs/stable/duckdb/metadata/list_files)

```sql
SELECT data_file
FROM ducklake_list_files('blackbox', 'traces', schema => 'main')
WHERE data_file = 's3://example-warehouse/path/to/trace-file.parquet';
```

在 Explorer 中核对 trace ID 和 span ID，并比较两个查询返回的 Parquet 路径。路径一致即可确认 Iceberg 引擎读取的是 Blackbox 已写入仓库的文件。
