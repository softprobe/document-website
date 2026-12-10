---
title: Softprobe Blackbox
---

# Softprobe Blackbox

**在本地或 [Softprobe Explorer](https://explorer.softprobe.ai) 中捕获全栈 Web、CLI 与 Agent 会话，审查步骤、HTTP 消息体与 Findings，并将真实链路转为可确定性回放的测试用例。**

Blackbox 提供单可执行文件（`blackbox`），基于 DuckLake/Parquet 内嵌 Explorer UI、OTLP 采集（`:4318` / `:4317`）、MCP 服务（`/mcp` 与 `blackbox mcp`）以及可移植 YAML 回放（`blackbox pull` / `blackbox replay`）；同时支持托管云端（`https://explorer.softprobe.ai`）与多角色 Kubernetes 集群部署。

## 从这里开始

1. **[快速开始](/zh/blackbox/getting-started)。** 安装单文件 `blackbox` 执行 `blackbox up`（零鉴权本地守护进程）与 `blackbox run`，或安装 `softprobe-blackbox` 接入托管云端。
2. **[用编码 Agent 快速开始](/zh/ui-testing/agent-quickstart)。** 按任务类型选择一句话指令（UI 测试、API 追踪或 AI Agent 观测）。
3. **[用编码 Agent 排查](/zh/blackbox/coding-agent-skills)。** 在 Cursor、Claude Code、Codex、OpenCode、Antigravity 中通过 `blackbox mcp` 或托管 `/mcp` 诊断 Session。
4. **[OpenCode 安装](/zh/blackbox/opencode)。** 插件、凭证与排障。
5. **[LangChain 安装](/zh/blackbox/langchain)。** Callback Handler（Python / TypeScript）。
6. **[概念](/zh/blackbox/concepts)。** Session 与 observation 形态。
7. **[从录制的会话生成 UI 测试](/zh/ui-testing/from-sessions)。** 将录制的浏览器会话编译为 `@playwright/test` 或 `e2e` 测试并校验后端出站 HTTP 调用。

## 其他 Softprobe 产品

| 产品 | 适用场景 |
|------|----------|
| **[UI 测试](/zh/ui-testing/)** | 从录制的会话或自然语言提示生成 `@playwright/test` 与零 LLM `e2e` 浏览器测试并校验后端出站请求 |
| **[Lisa](/zh/lisa/)** | 需要 AI QA Agent 按已批准策略评估会话并跟踪告警 |
| **[Arex](/zh/arex/)** | Java 录制 / 回放回归（JVM Agent） |
