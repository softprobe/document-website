---
title: 用 DataFusion 查询会话
---

# 用 DataFusion 查询会话

Blackbox 使用 `VARIANT` 列存储 span 属性。当前的 DataFusion DuckLake Connector 无法读取含有这种列的表。可以用 [DuckDB](/zh/blackbox/query/duckdb) 原位查询现有的工作区。[DataFusion DuckLake 类型支持](https://github.com/datafusion-contrib/datafusion-ducklake/blob/main/COMPATIBILITY.md#type-support)
