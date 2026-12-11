---
title: Blackbox CLI 与配置
---

# Blackbox CLI 与配置

用一个可执行文件启动 Blackbox。可在 Explorer 中查看采集到的会话，也可通过 MCP 连接编码 Agent。脚本和直接查询可以使用终端命令。

- **在本机运行。** 用 `blackbox up` 在回环地址启动 Explorer、MCP、查询 API 和 OTLP 接收，使用 SQLite 和本地 Parquet 文件。
- **在自己管理的服务器上运行。** 配置存储、监听地址和鉴权，然后运行 `blackbox serve --roles all`。参见[自托管 Blackbox](/zh/blackbox/self-hosting#run-one-server-with-postgresql)。

未指定子命令时，`blackbox` 会启动 `serve`。如需免配置启动本机实例，请明确运行 `blackbox up`。如果可执行文件未加入 `PATH`，可在解压目录中使用 `./bin/blackbox`。

## 连接编码 Agent

- **本机 Blackbox。** 将 Agent 直接连接到 `http://127.0.0.1:8090/mcp`。`blackbox up` 启动的回环地址工作区无需登录。
- **托管云端。** 连接到 `https://explorer.softprobe.ai/mcp`，然后从 Agent 发起登录。例如，在 Codex 中添加 Blackbox 后，运行 `codex mcp login blackbox` 会打开 Explorer OAuth 登录流程。OAuth 凭证由 Agent 保存和刷新。参见[用编码 Agent 排查](/zh/blackbox/coding-agent-skills)。

如果客户端需要 stdio，运行 `blackbox mcp`。它会将工具调用转发到选定服务的 `/mcp`，并在 CLI 连接配置含有访问令牌时随请求发送该令牌。

## 终端命令

| 任务 | 示例 |
| --- | --- |
| 为已埋点的应用设置 OTLP 并启动 | `blackbox run --agent otel --service checkout -- node server.js` |
| 搜索会话、查看会话或获取浏览器录制 | `blackbox sessions search`、`blackbox sessions get SESSION_ID`、`blackbox sessions recording SESSION_ID` |
| 搜索 trace 或查看单条 trace | `blackbox traces search --service checkout`、`blackbox traces get TRACE_ID` |
| 使用 LogQL 查询日志 | `blackbox logs search --query '{service_name="checkout"}'` |

将 `SESSION_ID` 和 `TRACE_ID` 替换为查询结果中的 ID。查询与连接配置命令支持 `--json`，便于脚本读取。使用 `blackbox COMMAND --help` 查看具体参数。

`blackbox run` 会将 OTLP 设置传给子进程。已使用 OpenTelemetry SDK 的应用可选用 `--agent otel`。默认的 `auto` 模式也会尝试为 Java 命令挂载 Java Agent。在 Linux 上可用 `--agent obi` 显式挂载 OBI。下载的 Agent 缓存于 `~/.blackbox/agents`。如果使用其他接收地址，传入 `--otlp-endpoint`。

## 配置放在哪里

| 想修改的设置 | 配置方式 |
| --- | --- |
| 本地数据目录或端口 | 使用 `blackbox up` 的参数。默认数据目录为 `~/.blackbox`，Explorer、API 与 MCP 监听 `127.0.0.1:8090`，OTLP/HTTP 监听 `127.0.0.1:4318`，OTLP/gRPC 监听 `127.0.0.1:4317`。 |
| 终端查询或 stdio 桥接连接的服务 | 使用 `blackbox login` 把连接配置保存到 `~/.blackbox/config.toml`。用 `blackbox use` 切换配置，也可用 `--profile` 或 `--url` 指定单次命令。 |
| 应用上报遥测的地址 | 配置应用的 OpenTelemetry exporter，或通过 `blackbox run` 启动应用。默认本地 OTLP/HTTP 基础地址是 `http://127.0.0.1:4318`，完整追踪地址是 `http://127.0.0.1:4318/v1/traces`。 |
| 自托管的 Catalog、Parquet 存储、监听地址或鉴权 | 使用 `blackbox serve`，通过 `CONFIG_FILE` 指定 YAML 文件，并设置服务端环境变量。参见[服务端示例](/zh/blackbox/self-hosting#run-one-server-with-postgresql)。 |

未设置 `CONFIG_FILE` 时，`serve` 会在当前工作目录查找 `config.yaml`。找不到该文件时，使用内置的服务端默认配置。

以下参数为第二个本地实例指定独立的数据目录和端口。

```bash
blackbox up --data-dir "$HOME/.blackbox-checkout" \
  --port 18090 --otlp-http-port 14318 --otlp-grpc-port 0
```

`--data-dir` 修改当前服务存放 SQLite Catalog 和 Parquet 数据的位置，CLI 仍从 `~/.blackbox/config.toml` 读取连接配置。可以用 `blackbox --url http://127.0.0.1:18090 sessions search` 查询这个实例，并向 `http://127.0.0.1:14318/v1/traces` 上报 OTLP/HTTP。将独立的 OTLP 端口设为 `0` 可关闭对应监听。

## 保存连接配置 {#save-a-connection-profile}

内置的 `local` 配置连接 `http://127.0.0.1:8090`。如需在终端查询托管的 Blackbox API，`blackbox login` 可以将已有的用户访问令牌存入 `~/.blackbox/config.toml`。CLI 连接配置与 Agent 直连 MCP 的 OAuth 凭证分别保存。将 `BLACKBOX_ACCESS_TOKEN` 设置为该服务的用户访问令牌，再运行以下命令。

```bash
SOFTPROBE_TOKEN="$BLACKBOX_ACCESS_TOKEN" \
  blackbox login --name team --url https://blackbox.example.com

blackbox --profile team sessions search --json
blackbox use local
```

`login` 保存服务的基础 URL 并选中新配置。`--url` 和 `--token` 可以覆盖单次命令的连接设置。请像保护其他含访问令牌的文件一样保护此配置文件。

工作区采集密钥（`spk_…`）用于应用上报遥测。查询托管工作区或连接 `blackbox mcp` 时使用用户访问令牌。用 `blackbox run` 启动上报至托管服务的应用时，请在 OTLP 鉴权请求头中设置应用的采集密钥。如果未设置 `OTEL_EXPORTER_OTLP_HEADERS`，`blackbox run` 会将当前连接配置的令牌放入此请求头。
