---
title: Query sessions with DataFusion
---

# Query sessions with DataFusion

Blackbox stores span attributes in `VARIANT` columns. The current DataFusion DuckLake connector does not read tables with these columns. Use [DuckDB](/en/blackbox/query/duckdb) to query the existing workspace in place. [DataFusion DuckLake type support](https://github.com/datafusion-contrib/datafusion-ducklake/blob/main/COMPATIBILITY.md#type-support)
