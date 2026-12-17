---
title: 通过 HTTP API 查询会话
---

# 通过 HTTP API 查询会话

在脚本、客服工具和内部应用中读取已录制的会话。按时间、用户、Agent 或模型搜索，再读取对应的会话或 trace，查看所需的调用和消息体。采用隔离式工作区存储时，还可以通过 HTTP 运行 DuckDB SQL。

## 选择查询地址

以下示例使用[本机运行 Blackbox](/zh/blackbox/getting-started#run-on-your-machine) 后的地址 `http://127.0.0.1:8090`。自托管时请使用服务器的基础 URL。在托管云端查询会话、trace 或 span 时，使用 `https://explorer.softprobe.ai/api/thelake`。如果部署启用了身份验证，请将 `BLACKBOX_API_KEY` 设为有查询权限的工作区 API 密钥，并在每个请求中添加 `-H "Authorization: Bearer $BLACKBOX_API_KEY"`。

## 查找 Travel OTA 会话

完成 [Travel OTA v3.0.0](/zh/blackbox/end-to-end-session-tracing)中的搜索、订座、支付和出票。将 `from` 和 `to` 设为本次运行的 UTC 时间范围。

```bash
BLACKBOX_URL=http://127.0.0.1:8090

curl -fsS "$BLACKBOX_URL/v1/sessions/search" \
  -H 'Content-Type: application/json' \
  --data '{
    "from": "2026-12-12T14:00:00Z",
    "to": "2026-12-12T15:00:00Z",
    "limit": 20
  }'
```

`items` 中的每条记录都包含 `session_id`、开始时间和错误数。要读取下一页，请保持筛选条件不变，并将返回的 `next_cursor` 作为 `cursor` 传入。

## 打开会话并查看 trace

将 `session-123` 换成搜索结果中的 `session_id`。如果 ID 含有保留字符，请先做 URL 编码。

```bash
curl -fsS "$BLACKBOX_URL/v1/sessions/session-123"
```

会话包含 span 及其 trace ID。将下方的示例 ID 换成要检查的调用所对应的 trace ID，即可读取完整 trace。

```bash
curl -fsS "$BLACKBOX_URL/v1/traces/4bf92f3577b34da6a3ce929d0e0e4736"
```

## 通过 HTTP 运行 DuckDB SQL {#run-duckdb-sql}

采用隔离式工作区存储时，向 Blackbox 的 `POST /v1/query/sql` 提交 `SELECT`。`blackbox up` 使用的 SQLite Catalog 和[隔离模式下自托管的 PostgreSQL](/zh/blackbox/self-hosting) 都支持这个接口。采用共享存储的工作区可以使用本文介绍的会话、trace 和 span 查询接口。

以下示例按服务和 HTTP 状态码统计会话里的调用。将 `session-123` 换成你的会话 ID。如果会话发生在 24 小时之前，请调整查询的时间范围。

```bash
curl -fsS "$BLACKBOX_URL/v1/query/sql" \
  -H 'Content-Type: application/json' \
  --data-binary @- <<'JSON'
{
  "sql": "SELECT service_name, http_response_status_code, count(*) AS spans FROM traces WHERE session_id = 'session-123' AND timestamp >= CAST((now() AT TIME ZONE 'UTC') - INTERVAL 24 HOUR AS TIMESTAMP_NS) AND timestamp < CAST(now() AT TIME ZONE 'UTC' AS TIMESTAMP_NS) GROUP BY service_name, http_response_status_code ORDER BY spans DESC LIMIT 20"
}
JSON
```

响应包含 `columns`、`rows` 和 `row_count`。你也可以[在 Softprobe Explorer 中运行 SQL](/zh/blackbox/query/explorer#run-sql-in-explorer)，或[让 DuckDB 直接连接 DuckLake Catalog](/zh/blackbox/query/duckdb)。

## 查询 trace、span 和日志

| 操作 | 接口 |
| --- | --- |
| 按时间范围搜索 trace | `POST /v1/traces/search` |
| 跨服务或按会话搜索 span | `POST /v1/spans/search` |
| 读取会话的浏览器画面录制 | `GET /v1/sessions/{session_id}/recording` |
| 读取指定 span 的属性和消息体 | `GET /v1/spans/{span_id}` |
| 用 TraceQL 查 trace，或用 LogQL 查日志 | [Tempo 兼容 API](/zh/blackbox/query/traceql)、[Loki 兼容 API](/zh/blackbox/query/logql) |

交互式排查时，可以[在 Softprobe Explorer 中打开会话](/zh/blackbox/query/explorer)，或[通过 MCP 让编码 Agent 查询](/zh/blackbox/query/mcp)。
