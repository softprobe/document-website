---
title: 用编码 Agent 快速开始
---

# 用编码 Agent 快速开始

在 Claude Code、Cursor、Codex、OpenCode 或 Antigravity 中，只需一句话即可自动完成 Softprobe 测试搭建、配置编写、用例生成与本地运行验证。

## 安装插件或技能

安装 `softprobe-blackbox` 插件（包含技能与托管 Blackbox MCP），或仅安装技能：

::: code-group

```text [Claude Code]
/plugin marketplace add softprobe/softprobe-plugin
/plugin install softprobe-blackbox@softprobe
```

```bash [OpenCode]
opencode plugin add @softprobe/opencode-blackbox
```

```bash [Cursor、Codex 或 Antigravity（仅安装技能）]
npx skills add softprobe/softprobe-plugin -g -y
```

:::

仅做无埋点 UI 测试（不校验后端 API 调用）时，无需注册 Explorer 账号、无需登录 MCP，也无需 `INGESTION_KEY`。

## 按任务类型选择一句话指令

在项目仓库中打开编码 Agent，发送对应任务的一句话指令：

| 任务类型 | 实现方式 | 一句话指令 | 是否需要账号 |
|---|---|---|---|
| **测试 Web UI** | 无需改动应用，用自然语言 `agent.act()`（可缓存到 `.e2e/cache/`）或 Playwright 测试核心流程 | `"Test this web app with Softprobe"` | 无需账号 |
| **测试移动端 UI** | 使用 `@softprobe/e2e/mobile` 或 Maestro 编写无埋点移动端流程测试 | `"Test this mobile app with Softprobe"` | 无需账号 |
| **同时校验 UI 与后端 API** | 通过 `trace.outboundHttp` 断言下游 API 调用的 UI 测试 | `"Set up Blackbox UI tests with backend API validation for this repo"` | 一键 OAuth |
| **从录制会话生成测试** | 基于 Explorer 会话生成确定性 Playwright 或移动端测试 | `"Generate an E2E test from https://blackbox.softprobe.ai/explorer?session=ses_..."` | 一键 OAuth |
| **追踪后端 API** | 使用 `obi.yaml` 或 OTLP 采集完整请求与响应载荷 | `"Set up Blackbox API tracing for this backend"` | 一键 OAuth |
| **观测 AI Agent** | 采集端到端 Agent 会话与 LLM、工具调用完整载荷 | `/blackbox:setup` 或 `"Set up Blackbox for this repo"` | 一键 OAuth |

## 编码 Agent 会自动完成什么

- **无埋点 UI 任务：** 编码 Agent 会自动分析页面路由并挑选一个核心用户流程（无需预先指定流程），安装 `@softprobe/e2e` 或移动端测试依赖，编写并运行真实测试，并在结束后展示如何继续扩展更多自然语言用例、接入 `trace.outboundHttp` 后端校验或从录制会话生成测试。
- **Cloud Blackbox 任务：** 检查 MCP 登录状态，必要时引导完成一键浏览器登录，调用 `bootstrap_project`（或 `get_ingestion_key`）确认工作区并获取 Workspace Ingestion Key，检查 `.gitignore` 后将 `INGESTION_KEY` 写入 `.env.local`，自动接入对应 SDK 或 `obi.yaml`（设置 `service.name` 与可选 `agent.name`），并立即通过真实请求或连通性检测验证数据上报。

## 相关指南

- [第一个 Web UI 测试](/zh/ui-testing/classic-web-first-test)
- [从录制的会话生成测试](/zh/ui-testing/from-sessions)
- [Blackbox 快速开始](/zh/blackbox/getting-started)
- [用编码 Agent 排查](/zh/blackbox/coding-agent-skills)
