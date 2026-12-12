---
title: Pi
---

# 追踪 Pi 会话

用 `@softprobe/pi` 将 Pi 编码 Agent 的会话发送到 Blackbox，在 Explorer 中查看用户提示、模型回复和工具调用的输入与输出。

## 准备工作 {#before-you-begin}

使用 Pi 1.8.x、Node.js 22.19 或更高版本，并在 Pi 中配置模型。在 [Explorer](https://explorer.softprobe.ai) 的 **Agents → + Connect agent** 获取工作区采集密钥。

## 安装并配置插件 {#install-and-configure-the-coding-agent-extension}

运行以下命令安装已发布的 `@softprobe/pi` 扩展。此安装方式已在 0.2.12 版本上验证。启动 Pi 前，在同一个终端中设置采集密钥。

```sh
pi install npm:@softprobe/pi
export INGESTION_KEY="<Ingestion Key>"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/json"
```

遥测默认发送到托管云端。自托管时，将 `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` 设为部署的完整 trace 上报地址。

## 查看会话 {#try-a-session}

启动 Pi，发起一次会调用工具的对话。等 Pi 回复后，在 [Explorer 的 Sessions](/zh/blackbox/query/explorer) 中打开刚才的会话，查看这一轮的提示、模型回复和工具结果。如果没有看到会话，请核对时间范围、采集密钥和上报地址，再重启 Pi。

Pi 的对话文本和工具结果可能含有敏感信息。在可以发送这些内容的工作区启用采集。

## 集成 Pi agent core

应用直接使用 `@earendil-works/pi-agent-core` 时，可以在 Node.js 启动时加载 `@softprobe/pi/register`，或通过 `attachPiAgent()` 接入。已有 OpenTelemetry SDK 的应用可沿用原有上报配置。完整的 [agent core、嵌入式 Pi 与采集配置](/en/blackbox/pi#trace-pi-agent-core-without-changing-code)见英文指南。

嵌入式 Pi 只需加载一次扩展。如果资源加载器已经注册了扩展工厂，请从嵌入式宿主的软件包列表中移除 npm 扩展，以免产生重复的 span。
