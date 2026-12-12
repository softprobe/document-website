---
title: Query sessions with DataFusion
---

# Query sessions with DataFusion

Blackbox stores span attributes in `VARIANT` columns. DataFusion 56.0.0 with `datafusion-ducklake` 0.10.0 listed the Blackbox table through the original PostgreSQL catalog. It returned `Unsupported DuckLake type: variant` during planning for both a span ID projection and a row count. Use [DuckDB](/en/blackbox/query/duckdb) to query the existing workspace in place. [DataFusion DuckLake type support](https://docs.rs/crate/datafusion-ducklake/0.10.0/source/COMPATIBILITY.md)
