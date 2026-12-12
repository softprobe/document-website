---
title: 通过 HTTP API 查询会话
---

# 通过 HTTP API 查询会话

在脚本、客服工具和内部应用中读取已录制的会话。按时间、用户、Agent 或模型搜索，再读取对应的会话或 trace，查看所需的调用和消息体。

## 选择查询地址

以下示例使用[本机运行 Blackbox](/zh/blackbox/getting-started#run-on-your-machine) 后的地址 `http://127.0.0.1:8090`。自托管时请使用服务器的基础 URL。托管云端使用 `https://explorer.softprobe.ai/api/thelake`。如果部署启用了身份验证，请将 `BLACKBOX_API_KEY` 设为有查询权限的工作区 API 密钥，并在每个请求中添加 `-H "Authorization: Bearer $BLACKBOX_API_KEY"`。

## 查找有错误的会话

将 `from` 和 `to` 设为实际采集到流量的 UTC 时间范围。

```bash
BLACKBOX_URL=http://127.0.0.1:8090

curl -fsS "$BLACKBOX_URL/v1/sessions/search" \
  -H 'Content-Type: application/json' \
  --data '{
    "from": "2026-12-12T14:00:00Z",
    "to": "2026-12-12T15:00:00Z",
    "has_errors": true,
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

## 查询 trace、span 和日志

| 操作 | 接口 |
| --- | --- |
| 按时间范围搜索 trace | `POST /v1/traces/search` |
| 跨服务或按会话搜索 span | `POST /v1/spans/search` |
| 读取指定 span 的属性和消息体 | `GET /v1/spans/{span_id}` |
| 用 TraceQL 查 trace，或用 LogQL 查日志 | [Tempo 兼容 API](/zh/blackbox/query/traceql)、[Loki 兼容 API](/zh/blackbox/query/logql) |

交互式排查时，可以[在 Softprobe Explorer 中打开会话](/zh/blackbox/query/explorer)，或[通过 MCP 让编码 Agent 查询](/zh/blackbox/query/mcp)。
