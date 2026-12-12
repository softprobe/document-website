---
title: 概念
---

# 概念

Softprobe Blackbox 中 Session、Step 与 OpenTelemetry 追踪采集的核心术语。

## Session

**Session** 是 Explorer 中看到的一次用户或 Agent 旅程，按会话身份、时间范围与有序 **Steps** 对 span 进行归组。

Blackbox 从 OpenTelemetry `gen_ai.conversation.id` 或 `session.id` 解析 Session 身份，并通过相同的 W3C `trace_id` 关联 OpenTelemetry eBPF Instrumentation（OBI）采集的后端 HTTP span。OpenCode 将一次编码 Agent 对话及关联的嵌套子 Agent 任务映射为一个 Session。LangChain 与 LangGraph 使用应用自身的 thread、chat 或 session ID（例如 `configurable.thread_id`），当应用已提供会话 ID 时，Softprobe 不会另行生成替代 UUID。

使用现有埋点[添加会话 ID 和可选消息体](/zh/blackbox/instrumentation/session-attributes)。

## Observation 与 Step

Blackbox 将遥测存储为 OTLP span，并在界面中显示为 Steps。每个 Step 保留上报方的 OpenTelemetry `service.name` 与 span kind（`INTERNAL`、`SERVER`、`CLIENT`、`PRODUCER` 或 `CONSUMER`）：

| 类型 | 作用 |
|------|------|
| **Agent** | 轮次或 Agent 编排根节点（`invoke_agent`、`opencode.turn`） |
| **Generation** | 携带消息、模型元数据与 token 用量的模型调用（`chat`、`generate_content`） |
| **Tool** | 携带参数与结果的工具执行（`execute_tool`） |
| **Chain、Retriever、Embedding、Guardrail、Evaluator** | 工作流、检索、向量、安全护栏与评分 span |

典型 Agent 轮次按 `agent` 到 `generation` 再到 `tool` 组织，工具 span 根据框架挂在 generation 或 agent 轮次之下。

Session 的 token 总量仅汇总叶子级用量 span，不会重复累加父级 Agent 汇总值。当推理模型返回的 `total_tokens` 大于 `input_tokens + output_tokens` 时，Blackbox 会保留上报的 `total_tokens`。浏览器 DOM 录制与 HTTP 消息体捕获 span 仅附加回放与负载上下文，不计入 Session 的步骤数。

## OpenTelemetry GenAI 原生兼容

Blackbox 在 `https://explorer.softprobe.ai/api/thelake/v1/traces` 原生接收标准 OTLP HTTP 追踪数据，无需添加自定义 Softprobe span 属性：

- **OpenTelemetry GenAI 语义约定（`gen_ai.*`）。** 自动识别 `gen_ai.operation.name`、`gen_ai.agent.name`、`gen_ai.conversation.id`、`gen_ai.request.model`、`gen_ai.provider.name`、`gen_ai.tool.name`、`gen_ai.usage.*`、`session.id` 与 `user.id`。
- **Arize OpenInference（`openinference.*`）。** 自动识别 `openinference.span.kind`（`AGENT`、`LLM`、`TOOL`、`CHAIN`、`RETRIEVER`、`EMBEDDING`、`GUARDRAIL`、`EVALUATOR`）、`llm.*` 模型与 token 属性、`session.id` 与 `user.id`。
- **Traceloop OpenLLMetry（`traceloop.*`）。** 自动识别 `traceloop.span.kind`（`workflow`、`agent`、`task`、`tool`）、`traceloop.entity.*`、`traceloop.association.properties.*` 与 `gen_ai.*` 模型属性。
- **Softprobe 与主流框架 SDK。** 可与 `@softprobe/opencode-plugin`、`softprobe[langchain]`、`@softprobe/langchain`、`@softprobe/vercel-ai-sdk`（以及 Vercel AI `ai.*` span）、`@softprobe/web-record` 和官方 OBI 配合使用。

请为浏览器前端、AI Agent 服务与后端服务分别设置独立的 `serviceName` 或 `OTEL_SERVICE_NAME`，以便 Explorer 的 **Graph** 与 **Span Detail** 视图清晰区分各服务层级与外部调用目标。

## Finding

**Finding** 是附加在 Session 或其内部 Steps 上的策略或审查信号。当工作区或规则绑定 Slack 频道时，Findings 会自动路由到对应频道。

## Workspace Ingestion Key、服务与 Agent 自动发现

- **Workspace Ingestion Key（`spk_...`）。** 每个工作区都会自动获得一把仅限遥测写入（ingest-only）的密钥用于上报 OTLP 数据，无需预先注册服务或 Agent，且该密钥无法读取 Session 或修改工作区设置。
- **服务（`service.name`）。** 浏览器前端、AI Agent 服务与后端服务会根据 OpenTelemetry `service.name` 资源属性自动出现。
- **Agent（`agent.name`）。** 当遥测 Span 携带 `agent.name`（`gen_ai.agent.name` 或 SDK 中的 `agentName` / `SOFTPROBE_AGENT_NAME`）时，AI Agent 会自动出现在 Explorer（`list_agents`）中。

## 相关指南

- [Lisa](/zh/lisa/)。按已批准策略评估 Agent 会话并跟踪分诊活动。
- [OpenCode 安装](/zh/blackbox/opencode)。配置 OpenCode 插件会话采集。
- [LangChain 安装](/zh/blackbox/langchain)。配置 LangChain 与 LangGraph 回调或 OpenTelemetry 采集。
- [用编码 Agent 排查](/zh/blackbox/coding-agent-skills)。在 Cursor、Claude Code、Codex、OpenCode 或 Antigravity 中诊断 Session。
