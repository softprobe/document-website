---
title: Query sessions with Polars
---

# Query sessions with Polars

Use Polars to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Install the Python `polars` package and scan the snapshot file from a Python process that can read it. Filter by session before collecting the results.

```python
import polars as pl

spans = (
    pl.scan_parquet("traces.parquet")
    .filter(pl.col("session_id") == "session-123")
    .select("trace_id", "span_id", "service_name", "http_response_status_code")
    .limit(20)
    .collect()
)
print(spans)
```

[Polars setup and reference](https://docs.pola.rs/api/python/stable/reference/api/polars.scan_parquet.html)
