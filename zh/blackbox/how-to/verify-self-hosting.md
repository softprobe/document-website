---
title: 验证自托管工作区
---

# 验证自托管工作区

1. 参考 [PostgreSQL 自托管示例](/zh/blackbox/self-hosting#run-one-server-with-postgresql)启动可执行文件，并为 Parquet 文件指定持久化目录。
2. 将接入 OpenTelemetry 的应用指向服务的 OTLP/HTTP traces 地址。回环地址示例使用 `http://127.0.0.1:8090/v1/traces`。发送一次请求，在 Explorer 中打开它的 trace。
3. 将 Agent 连接到同一服务的 `/mcp`，让它按 ID 查找这条 trace，并确认它能读取响应状态。
4. 用同一个 Catalog 和存储目录重启服务后，再次打开该 trace 链接。应能看到之前采集的 span。

如果要部署给团队使用，请先配置服务端鉴权和 HTTPS，再分享 Explorer 和 MCP 地址。启用采集鉴权后，给应用配置工作区采集密钥。
