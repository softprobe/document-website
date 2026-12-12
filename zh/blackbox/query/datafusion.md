---
title: 用 DataFusion 查询会话
---

# 用 DataFusion 查询会话

Blackbox 使用 `VARIANT` 列存储 span 属性。DataFusion 56.0.0 搭配 `datafusion-ducklake` 0.10.0 可以通过原始 PostgreSQL Catalog 列出 Blackbox 表。即使查询只选择 span ID 或统计行数，生成查询计划时也会返回 `Unsupported DuckLake type: variant`。可以用 [DuckDB](/zh/blackbox/query/duckdb) 原位查询现有的工作区。[DataFusion DuckLake 类型支持](https://docs.rs/crate/datafusion-ducklake/0.10.0/source/COMPATIBILITY.md)
