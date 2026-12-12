---
title: 用 Polars 查询会话
---

# 用 Polars 查询会话

使用 Polars 在 [Blackbox Parquet 快照](/zh/blackbox/query/duckdb#prepare-a-parquet-snapshot)中查找 span 和 HTTP 状态码。将 `session-123` 换成已采集的会话 ID。

安装 Python 的 `polars` 包，从能读取快照文件的 Python 进程中扫描文件。在获取结果之前，先按会话 ID 过滤。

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

[Polars 配置参考](https://docs.pola.rs/api/python/stable/reference/api/polars.scan_parquet.html)
