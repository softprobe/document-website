---
title: 用 DataFusion 查询会话
---

# 用 DataFusion 查询会话

使用 DataFusion 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

安装 Python 的 `datafusion` 包，并将快照文件放到 Python 进程能读取的位置。在 Session Context 中注册文件后运行 SQL。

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

[DataFusion 配置参考](https://datafusion.apache.org/python/user-guide/io/parquet.html)
