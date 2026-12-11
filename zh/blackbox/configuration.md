---
title: Blackbox 配置
---

# Blackbox 配置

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

## 上报遥测 {#send-telemetry}

已使用 OpenTelemetry 上报 trace 的应用可以直接使用以下设置。为每个服务设置不同的 `OTEL_SERVICE_NAME`。Trace 地址需要包含完整路径。

::: code-group

```bash [本机]
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:4318/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

```bash [自托管]
# 对应自托管指南中的单工作区回环地址示例。
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:8090/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

```bash [托管云]
# 在工作区设置中获取 INGESTION_KEY。
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://explorer.softprobe.ai/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

:::

本机示例使用单个工作区。启动 exporter 时，请使用未保存鉴权请求头的环境。接入托管云时，可[在 Explorer 复制默认采集密钥，或通过 MCP 获取](/zh/blackbox/getting-started#connect-an-app-to-managed-cloud)。此密钥用于写入遥测。

使用基础地址 `OTEL_EXPORTER_OTLP_ENDPOINT` 时，请省略 `/v1/traces`，exporter 会追加这段路径。在希望关联到同一会话的各部分之间传递相同的会话 ID。参见[会话](/zh/blackbox/concepts#session)。

使用 Softprobe SDK 上报评分时，将 `SOFTPROBE_BASE_URL` 设为 API 基础地址，例如托管云的 `https://explorer.softprobe.ai/api/thelake`。Trace 上报地址通过 OTLP 设置单独配置。

### 配置 OBI exporter {#configure-the-obi-exporter}

参见 [OBI 埋点指南](/zh/blackbox/instrumentation/obi)，配置进程选择、trace 上下文传递和可选消息体采集。

OBI Config v2 需要在 `obi.yaml` 中显式引用完整的上报地址。接入托管云时，添加下方的 `Authorization` 请求头。使用 `AUTH_MODE=local` 的本机工作区时，省略 `headers` 列表。

```yaml
tracer_provider:
  processors:
    - batch:
        exporter:
          otlp_http:
            endpoint: ${OTEL_EXPORTER_OTLP_TRACES_ENDPOINT}
            encoding: protobuf
            headers:
              - name: Authorization
                value: "Bearer ${INGESTION_KEY}"
```

## 保存连接配置 {#save-a-connection-profile}

内置的 `local` 配置连接 `http://127.0.0.1:8090`。如需在终端查询托管的 Blackbox API，`blackbox login` 可以将已有的用户访问令牌存入 `~/.blackbox/config.toml`。CLI 连接配置与 Agent 直连 MCP 的 OAuth 凭证分别保存。将 `BLACKBOX_ACCESS_TOKEN` 设置为该服务的用户访问令牌，再运行以下命令。

```bash
SOFTPROBE_TOKEN="$BLACKBOX_ACCESS_TOKEN" \
  blackbox login --name team --url https://blackbox.example.com

blackbox --profile team sessions search --json
blackbox use local
```

`login` 保存服务的基础 URL 并选中新配置。`--url` 和 `--token` 可以覆盖单次命令的连接设置。请像保护其他含访问令牌的文件一样保护此配置文件。

使用 `blackbox run` 启动向托管服务上报的应用时，请在 `OTEL_EXPORTER_OTLP_HEADERS` 中设置采集密钥。未设置该变量时，`blackbox run` 会把当前连接配置中的令牌传给 exporter。
