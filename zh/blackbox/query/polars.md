---
title: 用 Polars 查询会话
---

# 用 Polars 查询会话

通过 DuckDB 查询实时 DuckLake Catalog，并将结果作为 Polars DataFrame 使用。DuckDB 先按会话筛选，再将结果交给 Polars。

安装与部署兼容的 Python `duckdb` 和 `polars` 包。示例使用本地 SQLite Catalog，请替换其路径和 `session-123`。如果使用自托管的 PostgreSQL 仓库，请在同一个 Python 连接中接入[工作区的 PostgreSQL Catalog](/zh/blackbox/query/duckdb#connect-to-a-postgresql-catalog)。

```python
import duckdb

con = duckdb.connect()
con.execute("""
    ATTACH 'ducklake:sqlite:/absolute/path/to/catalog.sqlite'
    AS blackbox (READ_ONLY)
""")

spans = con.sql(
    """
    SELECT trace_id, span_id, service_name, http_response_status_code
    FROM blackbox.main.traces
    WHERE session_id = ?
    LIMIT 20
    """,
    params=["session-123"],
).pl()
print(spans)
```

[DuckDB 与 Polars 集成](https://duckdb.org/docs/stable/guides/python/polars)
