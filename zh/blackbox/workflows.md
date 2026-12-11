---
title: Blackbox 操作指南
---

# Blackbox 操作指南

跟踪一次失败的结账请求，从采集到定位问题。先用示例 trace 熟悉流程，再用同样的方法检查自己的应用、向编码 Agent 提问并与同事共享证据。

## 在本机排查一次示例故障 {#try-a-failed-checkout}

1. 使用默认端口运行 `./bin/blackbox up`。下载步骤见[在本机运行](/zh/blackbox/getting-started#run-on-your-machine)。
2. 下载 <a href="/examples/blackbox/sample-checkout.py" download>sample-checkout.py</a>，在另一个终端运行 `python3 sample-checkout.py`。脚本会向本机 Blackbox 实例发送一条模拟的结账失败 trace。
3. 打开脚本输出的 Explorer 链接。trace 从 `checkout` 开始，其中 `POST /checkout` 返回 HTTP `502`。如果尚未选中 `payments` 的 `POST /authorize` 服务端 span，点击选中它。
4. 在 **Response** 中查看 HTTP `503` 和 `processor_unavailable`。这个下游故障导致了结账失败。

如果在发送示例前已打开 Explorer，请在脚本输出 trace ID 后进入 **Traces**，点击 **Run query**。打开与该 ID 一致的 `POST /checkout` trace。

## 确认应用的首个会话 {#confirm-your-first-session}

1. 将应用的 OpenTelemetry exporter 指向 Blackbox。本机 OTLP/HTTP 的基础地址是 `http://127.0.0.1:4318`。接入托管云端时，使用[快速开始](/zh/blackbox/getting-started)中的 exporter 配置和工作区采集密钥。
2. 为各个已接入的服务设置不同的 `service.name`。在要关联的用户操作、Agent 和后端服务之间传递相同的会话 ID。参见[会话](/zh/blackbox/concepts#session)。
3. 执行一次便于辨认的操作，例如提交结账请求或让 Agent 预订行程。在 Explorer 中打开 **Sessions**，点击 **Refresh**，然后打开刚才产生的会话。
4. 检查刚才的请求或 Agent 轮次。如果接入了多个部分，确认它们的活动出现在同一个会话中。打开一个后端 span，查看响应状态和已采集的消息体。

如果没有看到会话，请检查工作区与 exporter 地址，然后发送一次新请求。如果缺少某个服务，请在 **Traces** 中查找其 span。如果 span 单独出现，请检查应用是否向该服务传递了相同的会话 ID。

## 用编码 Agent 排查会话 {#investigate-with-mcp}

1. 将编码 Agent 连接到 Blackbox MCP。本机实例使用 `http://127.0.0.1:8090/mcp`。托管云端用户可[在 Agent 中连接并登录](/zh/blackbox/coding-agent-skills)。
2. 把 Explorer 中的会话链接或会话 ID 发给 Agent，并询问需要核实的结果。

   > 用 Blackbox 排查这个会话。为什么助手说支付成功？找出相关的工具调用和支付响应。给出指向 Explorer 中故障 span 的链接，并说明 trace 能证实哪些结论。

3. 打开链接并查看选中的 span。用服务、操作和响应核对 Agent 的解释。如果 Agent 返回的是 ID，先打开对应的 trace，再选择它引用的 span。

如果 Agent 找不到会话，请在 Explorer 中核对工作区和会话 ID。如果缺少某个服务或消息体，请先确认对应的采集，再判断这部分请求发生了什么。

## 将故障 span 分享给同事 {#share-a-span}

1. 在团队的 Explorer 中打开 trace，选择要请同事查看的 span。
2. 选中 span 后复制浏览器地址。trace 链接包含 `trace` 和 `span` 查询参数。
3. 发出链接并说明要查看的证据。例如，请看 `payments` 的 `POST /authorize` 返回的 HTTP `503`。
4. 请同事在需要时切换到相同的工作区，再打开链接。链接应直接打开对应的 trace 并选中同一个 span。

## 验证自托管工作区 {#check-self-hosted}

1. 参考 [PostgreSQL 自托管示例](/zh/blackbox/self-hosting#run-one-server-with-postgresql)启动可执行文件，并为 Parquet 文件指定持久化目录。
2. 将接入 OpenTelemetry 的应用指向服务的 OTLP/HTTP traces 地址。回环地址示例使用 `http://127.0.0.1:8090/v1/traces`。发送一次请求，在 Explorer 中打开它的 trace。
3. 将 Agent 连接到同一服务的 `/mcp`，让它按 ID 查找这条 trace，并确认它能读取响应状态。
4. 用同一个 Catalog 和存储目录重启服务后，再次打开该 trace 链接。应能看到之前采集的 span。

如果要部署给团队使用，请先配置服务端鉴权和 HTTPS，再分享 Explorer 和 MCP 地址。应用通过配置好的接收地址上报，并使用工作区采集密钥。
