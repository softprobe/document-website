---
title: Blackbox CLI 与配置
---

# Blackbox CLI 与配置

使用同一个 `blackbox` 可执行文件启动服务、发送遥测、查询会话和回放请求。一个服务进程提供 OTLP 接收、Explorer、查询 API 与 MCP。

| 我想做什么 | 命令 | 运行方式 |
| --- | --- | --- |
| 在本机采集会话 | `blackbox up` | 在回环地址启动服务，使用 SQLite 和本地文件存储。 |
| 在自己管理的服务器上运行 Blackbox | `blackbox serve --roles all` | 启动同一组服务，由部署者配置存储、监听地址和鉴权。参见[自托管 Blackbox](/zh/blackbox/self-hosting#run-one-server-with-postgresql)。 |
| 查询会话或回放请求 | `blackbox sessions`、`traces`、`logs`、`pull`、`replay` | 在工作站或 CI 运行。查询和 `pull` 连接已启动的服务。默认由 CLI 执行回放。 |
| 连接编码 Agent | `blackbox mcp` 或服务的 `/mcp` URL | `blackbox mcp` 将 stdio 客户端连接到选定的服务。HTTP 客户端可直接连接 `/mcp`。 |

未指定子命令时，`blackbox` 会启动 `serve`。如需免配置启动本机实例，请明确运行 `blackbox up`。如果可执行文件未加入 `PATH`，可在解压目录中使用 `./bin/blackbox`。

## 常用命令

| 任务 | 示例 |
| --- | --- |
| 在本机启动服务 | `blackbox up` |
| 为已埋点的应用设置 OTLP 并启动 | `blackbox run --agent otel --service checkout -- node server.js` |
| 搜索会话、查看会话或获取浏览器录制 | `blackbox sessions search`、`blackbox sessions get SESSION_ID`、`blackbox sessions recording SESSION_ID` |
| 搜索 trace 或查看单条 trace | `blackbox traces search --service checkout`、`blackbox traces get TRACE_ID` |
| 使用 LogQL 查询日志 | `blackbox logs search --query '{service_name="checkout"}'` |
| 将 trace 保存为回放用例 | `blackbox pull TRACE_ID --name checkout-smoke` |
| 在测试实例中回放用例 | `blackbox replay .blackbox/cases/checkout-smoke.yaml --target http://127.0.0.1:8080` |
| 启动 stdio MCP 连接 | `blackbox --profile local mcp` |

将 `SESSION_ID` 和 `TRACE_ID` 替换为查询结果中的 ID。查询、连接配置、下载用例与回放命令支持 `--json`，便于脚本读取。使用 `blackbox COMMAND --help` 查看具体参数。

`blackbox run` 会将 OTLP 设置传给子进程。已使用 OpenTelemetry SDK 的应用可选用 `--agent otel`。默认的 `auto` 模式也会尝试为 Java 命令挂载 Java Agent。在 Linux 上可用 `--agent obi` 显式挂载 OBI。下载的 Agent 缓存于 `~/.blackbox/agents`。如果使用其他接收地址，传入 `--otlp-endpoint`。

`pull` 从选定的 Blackbox 服务读取 trace，并在当前工作目录的 `.blackbox/cases` 中保存可移植的 YAML 用例。使用 `--dir` 可指定其他目录。`replay` 将保存的请求发送到 `--target`，并与用例中的预期结果对比。使用 `--via-server` 可由选定的 Blackbox 服务执行回放。

## 配置放在哪里

| 想修改的设置 | 配置方式 |
| --- | --- |
| 本地数据目录或端口 | 使用 `blackbox up` 的参数。默认数据目录为 `~/.blackbox`，Explorer、API 与 MCP 监听 `127.0.0.1:8090`，OTLP/HTTP 监听 `127.0.0.1:4318`，OTLP/gRPC 监听 `127.0.0.1:4317`。 |
| 查询和 MCP 连接的服务 | 使用 `blackbox login` 把连接配置保存到 `~/.blackbox/config.toml`。用 `blackbox use` 切换配置，也可用 `--profile` 或 `--url` 指定单次命令。 |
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

内置的 `local` 配置连接 `http://127.0.0.1:8090`。如需连接托管的 Blackbox API，将 `BLACKBOX_ACCESS_TOKEN` 设置为该服务的用户访问令牌，再运行以下命令。

```bash
SOFTPROBE_TOKEN="$BLACKBOX_ACCESS_TOKEN" \
  blackbox login --name team --url https://blackbox.example.com

blackbox --profile team sessions search --json
blackbox use local
```

`login` 将基础 URL 和令牌保存在 `~/.blackbox/config.toml` 中，并选中新配置。`--url` 和 `--token` 可以覆盖单次命令的连接设置。请像保护其他含访问令牌的文件一样保护此配置文件。

工作区采集密钥（`spk_…`）用于应用上报遥测。查询托管工作区或连接 `blackbox mcp` 时使用用户访问令牌。用 `blackbox run` 启动上报至托管服务的应用时，请在 OTLP 鉴权请求头中设置应用的采集密钥。如果未设置 `OTEL_EXPORTER_OTLP_HEADERS`，`blackbox run` 会将当前连接配置的令牌放入此请求头。
