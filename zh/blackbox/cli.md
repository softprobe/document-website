---
title: Blackbox CLI
---

# Blackbox CLI

用一个可执行文件启动 Blackbox。可在 Explorer 中查看采集到的会话，也可通过 MCP 连接编码 Agent。脚本和直接查询可以使用终端命令。

- **在本机运行。** 用 `blackbox up` 在回环地址启动 Explorer、MCP、查询 API 和 OTLP 接收，使用 SQLite 和本地 Parquet 文件。
- **在自己管理的服务器上运行。** 配置存储、监听地址和鉴权，然后运行 `blackbox serve --roles all`。参见[自托管 Blackbox](/zh/blackbox/self-hosting#run-one-server-with-postgresql)。

未指定子命令时，`blackbox` 会启动 `serve`。如需免配置启动本机实例，请明确运行 `blackbox up`。如果可执行文件未加入 `PATH`，可在解压目录中使用 `./bin/blackbox`。

## 连接编码 Agent

- **本机 Blackbox。** 将 Agent 直接连接到 `http://127.0.0.1:8090/mcp`。`blackbox up` 启动的回环地址工作区无需登录。
- **托管云端。** 连接到 `https://blackbox.softprobe.ai/mcp`，然后从 Agent 发起登录。例如，在 Codex 中添加 Blackbox 后，运行 `codex mcp login blackbox` 会打开 Explorer OAuth 登录流程。OAuth 凭证由 Agent 保存和刷新。参见[用编码 Agent 排查](/zh/blackbox/coding-agent-skills)。

如果客户端需要 stdio，运行 `blackbox mcp`。它会将工具调用转发到选定服务的 `/mcp`，并在 CLI 连接配置含有访问令牌时随请求发送该令牌。

## 终端命令

| 任务 | 示例 |
| --- | --- |
| 采集完整的示例会话 | [运行 Travel OTA v3.0.0](/zh/blackbox/end-to-end-session-tracing) |
| 搜索会话、查看会话或获取浏览器录制 | `blackbox sessions search`、`blackbox sessions get SESSION_ID`、`blackbox sessions recording SESSION_ID` |
| 搜索 trace 或查看单条 trace | `blackbox traces search --service travel-ota`、`blackbox traces get TRACE_ID` |
| 使用 LogQL 查询日志 | `blackbox logs search --query '{service_name="travel-ota"}'` |

将 `SESSION_ID` 和 `TRACE_ID` 替换为查询结果中的 ID。查询与连接配置命令支持 `--json`，便于脚本读取。使用 `blackbox COMMAND --help` 查看具体参数。

`blackbox run` 会将 OTLP 设置传给子进程。已使用 OpenTelemetry SDK 的应用可选用 `--agent otel`。默认的 `auto` 模式也会尝试为 Java 命令挂载 Java Agent。下载的 Agent 缓存于 `~/.blackbox/agents`。如果使用其他接收地址，传入 `--otlp-endpoint`。

## 在 Linux 上显式挂载 OBI

在 Linux 应用主机上直接启动 Travel OTA 的 Go REST 可执行文件。执行命令时须具备 [OBI 所需的权限](https://opentelemetry.io/docs/zero-code/obi/setup/)。

```sh
blackbox run --agent obi --service travel-ota \
  --otlp-endpoint http://127.0.0.1:4318 -- /usr/local/bin/travel-ota
```

Blackbox 优先复用已缓存或安装的 OBI 可执行文件。如果没有可用文件，它会下载 Linux amd64 或 arm64 对应的官方 OBI v1.0.0 并验证归档文件的校验和。使用 `--offline` 可直接使用已有的可执行文件。设置 `SP_OBI_BIN` 为绝对路径可指定已安装的版本。

启动器会发送带有 Trace ID 的 HTTP Span。如需采集获准记录的请求和响应体，或直接报告会话 Baggage，请参阅 [OBI 配置指南](/zh/blackbox/instrumentation/obi)。

Exporter 和连接配置见[配置](/zh/blackbox/configuration)。
