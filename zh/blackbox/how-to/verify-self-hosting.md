---
title: 验证自托管工作区
---

# 验证自托管工作区

[安装 Blackbox](/zh/blackbox/self-hosting#choose-a-deployment)后，使用对应部署的 Explorer、MCP 和 trace 接收地址。拆分的 Helm 部署用[不同的 Service](/zh/blackbox/configuration#helm-services)接收遥测和处理查询。

1. 将[应用的 trace](/zh/blackbox/how-to/send-otlp-directly)发送到 OTLP/HTTP 端点。向应用发送一次请求，然后在 Explorer 中打开对应的 trace。
2. 将编码 Agent 连接到 MCP 端点。让它按 ID 查找这条 trace，并读取响应状态。
3. 使用同一个 Catalog 和 Parquet 存储重启 Blackbox。在 Explorer 中再次打开 trace，确认之前采集的 span 仍可查看。

如果要部署给团队使用，请先配置服务端鉴权和 HTTPS，再分享 Explorer 和 MCP 地址。启用采集鉴权后，给应用配置工作区采集密钥。
