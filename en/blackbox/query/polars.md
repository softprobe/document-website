---
title: Query sessions with Polars
---

# Query sessions with Polars

Query the live DuckLake catalog through DuckDB and work with the result as a Polars DataFrame. DuckDB applies the session filter before the rows reach Polars.

Install the Python `duckdb` and `polars` packages with versions compatible with the deployment. The example uses the local SQLite catalog. Replace its path and `session-123` with your catalog and session ID. For a self-hosted PostgreSQL warehouse, attach the [workspace’s PostgreSQL catalog](/en/blackbox/query/duckdb#connect-to-a-postgresql-catalog) in the same Python connection.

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

[DuckDB and Polars integration](https://duckdb.org/docs/stable/guides/python/polars)
