---
title: 用 Polars 查询会话
---

# 用 Polars 查询会话

通过 DuckDB 查询实时 DuckLake Catalog，并将结果作为 Polars DataFrame 使用。DuckDB 先按会话筛选，再将结果交给 Polars。

安装 DuckDB、Polars 和 PyArrow。这里以本地 SQLite Catalog 为例，请替换路径和会话参数。使用 PostgreSQL 和对象存储时，在同一个 DuckDB 连接中[接入工作区 Catalog](/zh/blackbox/query/duckdb#connect-to-a-postgresql-catalog)。 使用以 `Z` 结尾的 UTC 时间，秒的小数部分最多保留九位。

```sh
python -m pip install 'duckdb==2.0.1' 'polars==1.42.1' pyarrow
```

```python
import duckdb

con = duckdb.connect()
con.execute("""
    INSTALL ducklake; LOAD ducklake;
    INSTALL sqlite; LOAD sqlite;
    ATTACH 'ducklake:sqlite:/absolute/path/to/catalog.sqlite'
    AS blackbox (READ_ONLY)
""")

spans = con.sql(
    """
    SELECT trace_id, span_id, service_name, http_response_status_code,
           http_request_body, http_response_body
    FROM blackbox.main.traces
    WHERE session_id = ?
    AND timestamp >= CAST(? AS TIMESTAMP_NS)
    AND timestamp < CAST(? AS TIMESTAMP_NS)
    ORDER BY timestamp, trace_id, span_id
    """,
    params=["SESSION_ID", "FROM_UTC", "TO_UTC"],
).pl()
print(spans)
```

[DuckDB 与 Polars 集成](https://duckdb.org/docs/stable/guides/python/polars)
