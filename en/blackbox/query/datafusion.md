---
title: Query sessions with DataFusion
---

# Query sessions with DataFusion

Use DataFusion to find spans and HTTP status codes in a [Blackbox Parquet snapshot](/en/blackbox/query/duckdb#prepare-a-parquet-snapshot). Replace `session-123` with a captured session ID.

Install the Python `datafusion` package and put the snapshot file where the Python process can read it. Register the file in a session context and run SQL.

```python
from datafusion import SessionContext

ctx = SessionContext()
ctx.register_parquet("traces", "traces.parquet")
ctx.sql("""
SELECT trace_id, span_id, service_name, http_response_status_code
FROM traces
WHERE session_id = 'session-123'
LIMIT 20
""").show()
```

[DataFusion setup and reference](https://datafusion.apache.org/python/user-guide/io/parquet.html)
