---
title: Query sessions with Polars
---

# Query sessions with Polars

Query the live DuckLake catalog through DuckDB and work with the result as a Polars DataFrame. DuckDB applies the session filter before the rows reach Polars.

Install DuckDB, Polars, and PyArrow. The example connects to a local SQLite catalog. Replace the catalog path and session parameters. For PostgreSQL and object storage, establish the [workspace catalog connection](/en/blackbox/query/duckdb#connect-to-a-postgresql-catalog) on the same DuckDB connection. Use UTC bounds ending in `Z`, with up to nine fractional digits.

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

[DuckDB and Polars integration](https://duckdb.org/docs/stable/guides/python/polars)
