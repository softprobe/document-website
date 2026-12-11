---
title: OpenTelemetry eBPF Instrumentation（OBI）
---

# OpenTelemetry eBPF Instrumentation（OBI）

使用 OBI 从进程外追踪 Linux 上受支持的服务。它可生成后端 HTTP span，并在运行时与协议支持的情况下采集指定 HTTP 消息体。[支持的平台与安装说明](https://opentelemetry.io/docs/zero-code/obi/setup/)

## 在 Linux 上采集服务

安装支持 Config v2 的官方 OBI v1.0.0 或更新版本。此示例面向与 Blackbox 同一台主机上监听 8080 端口的应用。请修改端口，或通过可执行文件或 Kubernetes 选择器匹配你的服务。为服务指定不同的 OpenTelemetry 服务名。

将以下配置保存为 `obi.yaml`。消息体规则是可选的，仅采集 `POST /api/flights/search`。请仅对确实需要保留完整请求和响应的路由启用此规则。

```yaml
file_format: "1.0"
resource:
  attributes:
    - name: service.name
      value: travel-api
tracer_provider:
  processors:
    - batch:
        exporter:
          otlp_http:
            endpoint: http://127.0.0.1:4318/v1/traces
            encoding: protobuf
extensions:
  obi:
    version: "2.0"
    capture:
      policy:
        default_action: exclude
      rules:
        - action: include
          match:
            process:
              open_ports: "8080"
      engine:
        propagation:
          context_propagation: headers
      instrumentation:
        http:
          enabled:
            traces: true
          track_request_headers: true
          buffer_size: 8192
          payload_extraction:
            enabled: [enrichment]
            enrichment:
              policy:
                default_action:
                  headers: exclude
                  body: exclude
              rules:
                - action: include
                  type: headers
                  scope: request
                  match:
                    patterns: [baggage]
                - action: include
                  type: body
                  scope: all
                  match:
                    methods: [POST]
                    url_path_patterns: ["/api/flights/search"]
```

验证配置文件，在应用所在主机使用所需的 Linux 权限启动 OBI。

```bash
obi config validate ./obi.yaml
sudo obi -config ./obi.yaml
```

如果通过 Collector 转发，将 exporter 地址改为 Collector 的完整 OTLP/HTTP traces 地址。[本机 Collector 示例](/zh/blackbox/how-to/send-otlp-with-collector)使用 `http://127.0.0.1:14318/v1/traces`。托管云或其他 Blackbox 服务请使用该部署[对应的地址与鉴权](/zh/blackbox/configuration#configure-the-obi-exporter)。[OBI Config v2 配置参考](https://opentelemetry.io/docs/zero-code/obi/configure/config-v2/)

## 将 trace 关联到会话 {#connect-the-trace-to-a-session}

在浏览器、Agent 服务或其他上游应用的 span 上设置 [`session.id`](/zh/blackbox/instrumentation/session-attributes)。调用由 OBI 采集的服务时，保留 W3C `traceparent`，以便 Blackbox 将后端 span 关联到同一条 trace。

如果上游通过 W3C Baggage 传递会话，本示例会上报请求的 `baggage` header。Blackbox 可以从中读取 `session.id`。可向本机测试服务发送下列请求，在 Explorer 中查找 `travel-session-42`。

```bash
curl -X POST http://127.0.0.1:8080/api/flights/search \
  -H 'Content-Type: application/json' \
  -H 'baggage: session.id=travel-session-42' \
  -d '{"from":"LHR","to":"CDG"}'
```

打开会话并查看服务端 span。如果该路由支持消息体采集，可在 span 详情中查看请求和响应。如果没有消息体，请检查 OBI 对运行时与协议的支持、路由规则和采集缓冲区。也可以用应用的[语言 SDK](/zh/blackbox/instrumentation/#language-guides)添加消息体。如果只看到 HTTP trace，请检查它是否与会话中的 span 具有同一个 trace ID，或携带 baggage header。[OBI trace 上下文传递](https://opentelemetry.io/docs/zero-code/obi/distributed-traces/)
