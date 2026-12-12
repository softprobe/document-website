---
title: 确认应用的首个会话
---

# 确认应用的首个会话

1. [直接上报 span](/zh/blackbox/how-to/send-otlp-directly)，或[通过 Collector 转发](/zh/blackbox/how-to/send-otlp-with-collector)。
2. 为各个已接入的服务设置不同的 `service.name`。在要关联的用户操作、Agent 和后端服务之间传递相同的会话 ID。参见[会话](/zh/blackbox/concepts#session)。
3. 执行一次便于辨认的操作，例如提交结账请求或让 Agent 预订行程。在 Explorer 中打开 **Sessions**，点击 **Refresh**，然后打开刚才产生的会话。
4. 检查刚才的请求或 Agent 轮次。如果接入了多个部分，确认它们的活动出现在同一个会话中。打开一个后端 span，查看响应状态和已采集的消息体。

如果没有看到会话，请检查工作区与 exporter 地址，然后发送一次新请求。如果缺少某个服务，请在 **Traces** 中查找其 span。如果 span 单独出现，请检查应用向该服务传递的会话 ID 和 trace 上下文。
