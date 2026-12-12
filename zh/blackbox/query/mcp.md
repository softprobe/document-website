---
title: 通过 MCP 查询会话
---

# 通过 MCP 查询会话

让编码 Agent 查找已录制的会话，追踪跨服务调用，并找出能说明问题的具体 span。通过 Blackbox MCP，Agent 可以在与你讨论代码的同一个对话里读取会话摘要、trace、日志和已采集的消息体。

[将 Agent 连接到本机 Blackbox](/zh/blackbox/getting-started#connect-local-mcp)，或[连接并登录托管云端](/zh/blackbox/coding-agent-skills)。如果你能访问多个云端工作区，请告诉 Agent 要查询哪个。

## 按时间范围查找会话

试试下面的提示词，把时间范围改为你要排查的时段。

```text
用 Blackbox 查找过去一小时内出现错误的会话。打开最近一条匹配的
会话，找出失败的服务和操作，并读取失败 span 中采集的响应。
请给出会话 ID、trace ID 和 span ID，我要在 Explorer 中核对。
```

如果知道 Agent 名称或用户 ID，可以把它们加到提示词里。在 [Softprobe Explorer](/zh/blackbox/query/explorer) 中打开找到的会话，就能在 Session Graph 里查看对应的调用。

## 查询相关证据

| 想查找的内容 | MCP 工具 |
| --- | --- |
| 指定时段内符合错误状态、用户、Agent 或模型条件的会话 | `search_sessions` |
| 已知的会话及其跨服务调用 | `get_session`、`get_session_spans` |
| 某个服务的 span、完整 trace 或单个 span 的消息体 | `search_spans`、`get_trace`、`get_span` |
| 与会话或 trace 关联的日志 | `logs_by_session`、`logs_by_trace` |

## 用 DuckDB SQL 进一步分析

让 Agent 先通过 MCP 找到会话及其时间范围，再把这些值用于 SQL 查询。采用隔离式工作区存储时，有终端访问权限的 Agent 可以把查询提交到本机或自托管 Blackbox 的 [HTTP SQL 接口](/zh/blackbox/query/http-api#run-duckdb-sql)。

```text
用 Blackbox MCP 找到过去一小时内最近一个出现错误的会话。
然后通过 Blackbox 的 HTTP API 运行 DuckDB SQL，按服务和
HTTP 状态码统计这个会话里的 span。请给出统计结果和会话 ID。
```

[排查已知会话](/zh/blackbox/how-to/investigate-with-mcp)，或[在脚本中通过 HTTP API 查询](/zh/blackbox/query/http-api)。
