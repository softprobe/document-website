---
title: 通过 MCP 查询会话
---

# 通过 MCP 查询会话

让编码 Agent 查找已录制的会话，追踪跨服务调用，并找出能说明问题的具体 span。通过 Blackbox MCP，Agent 可以在与你讨论代码的同一个对话里读取会话摘要、trace、日志和已采集的消息体。

[将 Agent 连接到本机 Blackbox](/zh/blackbox/getting-started#connect-local-mcp)，或[连接并登录托管云端](/zh/blackbox/coding-agent-skills)。该服务使用 MCP `2026-07-28`，并通过 `io.modelcontextprotocol/skills` 提供排查技能。如果你能访问多个云端工作区，请告诉 Agent 要查询哪个。

## 按时间范围查找会话

运行 [Travel OTA](/zh/blackbox/end-to-end-session-tracing)演示。将 `SESSION_ID` 换成 Explorer 中的会话 ID，并提供运行的 UTC 时间范围。

```text
用 Blackbox 打开我的 Travel OTA 会话 SESSION_ID，在本次运行时段内找到
搜索、订座、支付和出票 span。请给出 trace ID、span ID 和采集到的结果，
以便我在 Explorer 中核对。
```

如果知道 Agent 名称或用户 ID，可以把它们加到提示词里。在 [Softprobe Explorer](/zh/blackbox/query/explorer) 中打开找到的会话，就能在 Session Graph 里查看对应的调用。

## 查询相关证据

| 想查找的内容 | MCP 工具 |
| --- | --- |
| 指定时段内符合错误状态、用户、Agent 或模型条件的会话 | `search_sessions` |
| 已知的会话及其跨服务调用 | `get_session`、`get_session_spans` |
| 会话的浏览器画面录制 | `get_session_ui_recording` |
| 某个服务的 span、完整 trace 或单个 span 的消息体 | `search_spans`、`get_trace`、`get_span` |
| 与会话或 trace 关联的日志 | `logs_by_session`、`logs_by_trace` |

Span 工具不返回画面录制。浏览器画面录制用 `get_session_ui_recording`，点击和页面时间线用 `get_session_semantic_actions`。

## 用 DuckDB SQL 进一步分析

让 Agent 先通过 MCP 找到会话及其时间范围，再把这些值用于 SQL 查询。采用隔离式工作区存储时，有终端访问权限的 Agent 可以把查询提交到本机或自托管 Blackbox 的 [HTTP SQL 接口](/zh/blackbox/query/http-api#run-duckdb-sql)。

```text
用 Blackbox MCP 打开我的 Travel OTA 会话 SESSION_ID，并确定其 UTC 时间范围。
通过 Blackbox HTTP SQL 接口，按服务和 HTTP 状态码统计这个会话里的 span。
请给出统计结果和会话 ID。
```

[排查已知会话](/zh/blackbox/how-to/investigate-with-mcp)，或[在脚本中通过 HTTP API 查询](/zh/blackbox/query/http-api)。
