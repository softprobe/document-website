---
title: Softprobe UI Testing
---

# Softprobe UI 测试

预订页面显示“成功”，但应用是否真的请求邮件服务发送了确认邮件？只检查页面无法回答这个问题。

Softprobe UI Testing 支持面向 Web 和移动应用的 AI 辅助端到端测试。对于 Web，`e2e` 运行器可以使用 AI 模型执行你描述的操作，例如搜索并预订航班。对于移动应用，coding agent 可以生成脚本化测试，在 Android 模拟器或 iPhone 模拟器中运行应用。两种测试都能检查你指定的结果，例如是否显示航班或预订确认信息。

结合 Blackbox 和后端跟踪，测试还可以检查确认邮件请求；如果请求缺失，可以链接到相关链路。你也可以在现有 Playwright 测试中添加这些检查。这需要配置服务端，也不能证明邮件已经送达。

开始时无需配置后端跟踪，就可以测试 Web 或移动应用的 UI。需要验证应用服务端发出的请求时，再添加后端跟踪。

## 选择起点

- **使用 coding agent（推荐）：**[按任务选择一句话指令](/zh/ui-testing/agent-quickstart)，覆盖 Web、移动端、后端 API 校验与录制会话生成（`generate_e2e_test`）。
- **测试 Web 应用：**[编写第一个 AI 辅助 Web 测试](/zh/ui-testing/classic-web-first-test)，搜索航班并完成预订。
- **测试移动应用：**在 Android 模拟器或 iPhone 模拟器中[生成并运行第一个移动端 UI 测试](/zh/ui-testing/mobile-first-test)。
- **检查后端请求：**[为现有 Playwright 测试添加检查](/zh/ui-testing/web#playwright-fixture)，或查看[后端检查教程](/zh/ui-testing/tutorial)。
- **从录制会话开始：**使用 Explorer 中的 **Copy test prompt** 按钮[从录制的会话生成测试](/zh/ui-testing/from-sessions)。

## Web 示例：航班预订

这个旅行示例搜索从伦敦到巴黎的航班。UI 测试可以检查是否出现航班，再完成预订并检查支付成功消息。

[编写第一个 Web UI 测试](/zh/ui-testing/classic-web-first-test)，检查这个流程。

![旅行示例中的航班搜索结果](/img/ui-testing/travel-search-results.png)

视频展示同一示例的预订过程，使用虚构的乘客信息和测试卡。视频是浏览器操作演示，不是自动化测试通过的录屏。

<video controls playsinline preload="metadata" width="1280" height="720" poster="/img/ui-testing/travel-booking-confirmation.png" style="width: 100%; height: auto;">
  <source src="/videos/ui-testing/travel-booking.mp4" type="video/mp4">
  <track kind="captions" src="/videos/ui-testing/travel-booking.zh.vtt" srclang="zh" label="中文" default>
  <track kind="captions" src="/videos/ui-testing/travel-booking.en.vtt" srclang="en" label="English">
  <a href="/videos/ui-testing/travel-booking.mp4">下载预订演示视频</a>
</video>

<details>
<summary>视频内容说明</summary>
<p>旅客选择伦敦希思罗机场和巴黎戴高乐机场，搜索并选择航班。随后填写虚构的乘客和联系信息，确认预订并使用测试卡支付。示例网站显示预订参考号和支付成功消息。视频没有声音，也没有验证邮件是否送达。</p>
</details>

## 扩展测试以检查后端请求

页面显示“成功”，不代表应用真的向邮件服务发出了邮件请求。启用 Softprobe 跟踪后，可以检查服务端请求并查看关联链路。可能需要开发人员为服务端启用跟踪。检查请求并不能证明邮件已经送达。

- [比较不同的采集方式](/zh/ui-testing/frontend-instrumentation)
- [查看后端请求检查教程](/zh/ui-testing/tutorial)
- [从录制的用户操作生成测试](/zh/ui-testing/from-sessions)（需要先采集会话）

需要采集浏览器会话（包括手动测试会话）并据此生成测试时，可以接入前端 SDK。

平台专属选项请参阅 [Web 测试](/zh/ui-testing/web)和[移动端测试](/zh/ui-testing/mobile)。
