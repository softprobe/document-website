---
title: 用 DataFusion 查询会话
---

# 用 DataFusion 查询会话

使用 Iceberg 表提供程序在 DataFusion 中查询 Blackbox 会话。元数据桥接指向 DuckLake 的原始文件，DataFusion 原位读取这些文件，无需复制仓库数据。

## 通过 Iceberg 读取会话的标量字段

Python DataFusion 54.0.0 通过现有的无分区 Iceberg 元数据读取了 Blackbox 的原始 Parquet 文件。示例使用 PyIceberg 0.12.0 和 pyiceberg-core 0.11.0。该表提供程序针对 DataFusion 主版本 54 构建，DataFusion 55.0.0 会因 ABI 不兼容拒绝加载。

选择已刷入 Parquet 的 DuckLake 快照，使用现有的 [Iceberg 元数据桥接](/zh/blackbox/query/iceberg) 和只读存储权限。示例使用本地临时元数据文档投影 span ID、服务、HTTP 路径、状态及请求和响应体。查询继续使用原有 Iceberg manifest，只读取仓库中的原始文件。验证中，源快照 57 的 71 条有序 span 和 14 对 HTTP 请求及响应体均与 DuckDB 的结果一致，Iceberg 扫描计划也指向相同的两个原始 Parquet 文件。[运行 DataFusion 验证](https://github.com/softprobe/blackbox/tree/feat/rc/examples/iceberg#read-scalar-session-data-with-datafusion)

如需使用完整模式、纳秒级时间过滤或查询尚未刷入 Parquet 的 DuckLake 数据，请使用 [DuckDB 只读查询](/zh/blackbox/query/duckdb)。

## 确认原生 DuckLake Connector 兼容性

Blackbox 使用 `VARIANT` 列存储 span 属性。DataFusion 56.0.0 搭配 `datafusion-ducklake` 0.10.0 可以通过原始 PostgreSQL Catalog 列出 Blackbox 表。即使查询只选择 span ID 或统计行数，生成查询计划时也会返回 `Unsupported DuckLake type: variant`。[DataFusion DuckLake 类型支持](https://docs.rs/crate/datafusion-ducklake/0.10.0/source/COMPATIBILITY.md)
