---
title: 用编码 Agent 快速开始
---

# 用编码 Agent 快速开始

在 Claude Code、Cursor、Codex、OpenCode 或 Antigravity 中，只需一句话即可自动完成 Softprobe 测试搭建、配置编写、用例生成与本地运行验证。

## 1. 安装 Softprobe 插件或技能

安装 `softprobe-blackbox` 插件（包含技能与托管 Blackbox MCP），或仅安装技能：

::: code-group

```text [Claude Code]
/plugin marketplace add softprobe/softprobe-plugin
/plugin install softprobe-blackbox@softprobe
```

```bash [OpenCode]
opencode plugin add @softprobe/opencode-blackbox
```

```bash [Cursor / Codex / Antigravity（仅安装技能）]
npx skills add softprobe/softprobe-plugin -g -y
```

:::

仅做无埋点 UI 测试（不校验后端 API 调用）时，无需注册 Explorer 账号、无需登录 MCP，也无需 `INGESTION_KEY`。

## 2. 按角色与任务选择一句话提示

在项目仓库中向编码 Agent 发送对应的一句话指令：

| 角色 | 任务 | 推荐方式 | 一句话指令 | 是否需要账号 |
|---|---|---|---|---|
| **测试人员** | 测试 Web UI | 无埋点 UI 测试（`@softprobe/e2e` / Playwright） | `"Set up Softprobe UI tests for this web app"` | 无需账号 |
| **测试人员** | 测试移动端 UI | 无埋点移动端测试（`@softprobe/e2e/mobile` / Maestro） | `"Set up Softprobe mobile UI tests for this app"` | 无需账号 |
| **测试 / 开发** | 测试 Web 或移动端 UI + API | 带后端 API 校验的 UI 测试（`trace.outboundHttp`） | `"Set up Blackbox UI tests with backend API validation for this repo"` | 一键 OAuth |
| **测试 / 开发** | 从录制会话生成 UI + API 测试 | 基于 Explorer 会话生成确定性 Playwright / 移动端测试 | `"Generate an E2E test from https://explorer.softprobe.ai?session=ses_..."` | 一键 OAuth |
| **开发人员** | 测试后端 API 与调用链 | 全载荷后端链路追踪（`obi.yaml` / OTLP） | `"Set up Blackbox API tracing for this backend"` | 一键 OAuth |
| **开发人员** | 观测 AI Agent | 端到端 Agent 会话与 LLM/工具载荷追踪 | `/blackbox:setup` 或 `"Set up Blackbox for this repo"` | 一键 OAuth |

## 3. 接下来会自动发生什么

- **无埋点 UI 路径（第 1、2 行）：** 编码 Agent 会检查本地仓库、安装 `@softprobe/e2e` 或移动端测试工具、编写首个可运行测试，并在本地运行至通过。
- **Cloud Blackbox 路径（第 3 至 6 行）：** 编码 Agent 会检查 MCP 登录状态，必要时引导完成一键浏览器登录，调用 `bootstrap_project` 创建或复用工作区与 Agent，将 `INGESTION_KEY` 写入 `.env.local`（同时检查 `.gitignore`），自动接入对应 SDK 或 `obi.yaml`，并立即验证数据上报是否成功。

## 相关指南

- [第一个 Web UI 测试](/zh/ui-testing/classic-web-first-test)
- [从录制的会话生成测试](/zh/ui-testing/from-sessions)
- [Blackbox 快速开始](/zh/blackbox/getting-started)
- [用编码 Agent 排查](/zh/blackbox/coding-agent-skills)
