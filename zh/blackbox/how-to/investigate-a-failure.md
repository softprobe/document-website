---
title: 通过完整消息体排查故障
---

# 通过完整消息体排查故障

即使后端返回 HTTP `200`，Agent 也可能执行错误的操作。在 [Softprobe 首页的 BillingAgent 示例](https://www.softprobe.ai/#explorer)中，`billing-api` 的 `POST /v1/credits` 调用成功。打开已采集的请求体，查看审批字段。金额为 2,500 美元，`approved_by` 却为 `null`。从 Trajectory 找到发起这项操作的工具调用，在 Session Graph 中打开请求体，对照你的审批规则。

## 查看一次已录制的订票会话

这段录屏来自 Travel OTA 演示应用实际采集的一次航班搜索和订票会话。无需配置应用，即可暂停查看每一步。

<video controls playsinline preload="none" poster="/videos/blackbox/session-walkthrough.webp" aria-label="Blackbox 航班搜索演示" style="display: block; width: 100%; height: auto; border-radius: 8px;">
  <source src="/videos/blackbox/session-walkthrough.mp4" type="video/mp4">
  <track kind="captions" src="/videos/blackbox/session-walkthrough.zh.vtt" srclang="zh" label="中文" default>
</video>

1. 在 **0:00** 查看 **Web Replay**，了解旅客搜索航班和订票时实际看到了什么。
2. 在 **0:05** 查看 **Trajectory** 中的 `travel_search` 工具结果。到 **0:10** 查看失败的 `travel_prepare` 调用。工具提示需要选择本会话搜索结果中的报价，问题出在报价选择上。
3. 在 **0:12** 通过 **Session Graph** 从 `travel_search` 追踪到 `travel-ota` 和航空公司的 `POST /ndc/v21.3/airshopping` span。到 **0:17** 查看 HTTP 请求体和响应体，确认航空公司实际返回了哪些报价。

排查自己的会话时，打开包含证据的 span，[分享精确链接](/zh/blackbox/how-to/share-a-span)。如果想自己生成全链路会话，可[运行已接入采集的旅行演示应用](/en/blackbox/end-to-end-session-tracing)（英文）。
