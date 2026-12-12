---
title: Softprobe Blackbox
---

# Softprobe Blackbox

你的业务依靠软件运转。需要回看时，你能看清其中多少细节？

**Blackbox 是一款面向 AI Agent、Web 应用和后端服务的端到端全保真会话追踪工具。**

它就像业务的飞行记录仪，记录客户做了什么、模型接收和生成了什么、Agent 调用了哪些工具，以及服务返回了什么。你可以用可控的成本大规模保留这些记录，了解哪些流程顺利完成、客户在哪里卡住，以及 Agent 如何处理真实请求。

- **在 [Softprobe Explorer](https://explorer.softprobe.ai) 中检查完整会话。** 回放浏览器操作，查看模型输入与输出，从工具调用一路追踪到后端，并查看完整的 HTTP 请求体与响应体。Trajectory 按顺序展示发生了什么，Session Graph 呈现调用之间的关联。
- **沿用现有工具。** 通过 OTLP 直接发送 OpenTelemetry trace 和日志，或由 Collector 转发。在内置的 Explorer 中查询会话，在 Grafana 中用 TraceQL 和 LogQL 查询 trace 和日志，或用 DuckDB、Spark、Trino、ClickHouse、Databricks、Athena、BigQuery 和 Snowflake 分析开放 Parquet 数据。
- **保留曾因成本而舍弃的证据。** 团队为了控制存储成本，会对 trace 采样或丢弃消息体。Blackbox 使用压缩 Parquet 存储，可以经济地大规模保留完整 HTTP 消息体、模型消息和工具结果。自托管时，你可以选择将数据存在哪里。
- **加速常用查询。** 将 `user.id` 或 `order.id` 等常用查询属性提升为有类型的列。TheLake 基准测试中，使用提升后的列进行工作流分组，查询速度提升了**约 3 到 6 倍**。[列提升](/zh/blackbox/query/column-promotion) · [基准测试](https://github.com/softprobe/thelake/blob/main/docs/benchmarks/report.md#2-workspace-column-promotion-promoted-vs-variant-sql--sml-read-scaling)

## 在 Explorer 中查看示例会话 {#watch-a-session-in-explorer}

跟踪一次航班搜索，从旅客的浏览器操作一直看到航空公司的响应。浏览器回放还原旅客看到的内容，Trajectory 展示模型输入和工具结果，Session Graph 则呈现这次搜索背后的 HTTP 请求与响应。

<video controls playsinline preload="none" poster="/videos/blackbox/session-walkthrough.webp" aria-label="Blackbox 航班搜索演示" style="display: block; width: 100%; height: auto; border-radius: 8px;">
  <source src="/videos/blackbox/session-walkthrough.mp4" type="video/mp4">
  <track kind="captions" src="/videos/blackbox/session-walkthrough.zh.vtt" srclang="zh" label="中文" default>
</video>

## 从第一性原理看可观测性 {#observability-from-first-principles}

**完整采集会话，按需查询。** Blackbox 将完整记录保留在低成本对象存储中。即使历史数据不断增长，也可以按会话 ID 和时间范围缩小读取范围。

美国东部（弗吉尼亚北部）的 S3 Standard 前 50 TB，每 GB 每月只需 2.3 美分。[Amazon S3 定价](https://aws.amazon.com/s3/pricing/)

**1 GB 能存多少会话？** [TheLake](https://github.com/softprobe/thelake) 是为 Blackbox 存储会话的开源数据湖。在其 2026 年 12 月 8 日的基准测试中，32 个 writer 将 29,175,360 个带完整消息体的 span 写入 Google Cloud Storage，占用 196.37 GB 压缩 Parquet 存储。每个基准会话包含 160 个 span，平均约占 1.1 MB。按相同的数据密度，50 个完整会话约占 54 MB，1 GB 是其 10 倍以上。[TheLake 基准测试与负载](https://github.com/softprobe/thelake/blob/main/docs/benchmarks/report.md#1-sustained-full-payload-ingestion--single-session-read-1w-to-32w)

**一次会话查询需要读取多少数据？** 在同一项基准测试中，查询跳过了超过 99% 的 Parquet 文件。预热后的查询延迟中位数为 396 毫秒，返回会话中全部 160 个 span。[TheLake 会话读取基准测试](https://github.com/softprobe/thelake/blob/main/docs/benchmarks/report.md#1-sustained-full-payload-ingestion--single-session-read-1w-to-32w)

## 查询会话 {#query-your-sessions}

- **内置 Explorer。** [在 Softprobe Explorer 中查找会话和运行 SQL](/zh/blackbox/query/explorer)。
- **Agent 与自动化。** 通过 [MCP](/zh/blackbox/query/mcp) 让编码 Agent 查找和检查会话，或通过 [HTTP API](/zh/blackbox/query/http-api) 接入脚本和内部工具。
- **Trace 与日志。** [Grafana](/zh/blackbox/query/grafana)、[TraceQL](/zh/blackbox/query/traceql)、[LogQL](/zh/blackbox/query/logql)
- **读取 DuckLake 表。** [DuckDB](/zh/blackbox/query/duckdb)、[Spark](/zh/blackbox/query/spark)、[Trino](/zh/blackbox/query/trino)、[DataFusion](/zh/blackbox/query/datafusion)
- **接入 Iceberg 表。** [ClickHouse](/zh/blackbox/query/clickhouse)、[Databricks](/zh/blackbox/query/databricks)、[Amazon Athena](/zh/blackbox/query/athena)、[BigQuery](/zh/blackbox/query/bigquery)、[Snowflake](/zh/blackbox/query/snowflake)、[Presto](/zh/blackbox/query/presto)、[Flink](/zh/blackbox/query/flink)、[Hive](/zh/blackbox/query/hive)、[Impala](/zh/blackbox/query/impala)、[StarRocks](/zh/blackbox/query/starrocks)、[Dremio](/zh/blackbox/query/dremio)
- **用 Python 分析。** [Polars](/zh/blackbox/query/polars)

DuckLake 客户端读取 Catalog 并直接查询现有的 Parquet 文件。可以先用 [DuckDB](/zh/blackbox/query/duckdb)，也可以选择支持你的 Catalog 版本和存储的 Connector。对于 Iceberg 引擎，可以[通过 Iceberg Catalog 提供这些表](/zh/blackbox/query/iceberg)。我们可以协助接入直接读取现有文件的桥接。[DuckLake 客户端](https://ducklake.select/docs/stable/#list-of-ducklake-clients)

## Blackbox 能做什么

- **用 Explorer 里的一条提示完成安装** — 粘贴到编码 Agent（Cursor、Claude Code、Codex 或 OpenCode）
- **捕获完整 Session** — 浏览器活动、OBI 后端 HTTP 消息体，以及用户轮次、生成、工具、重试与错误
- **在 Explorer 中审查** — Sessions、Graph、Trajectory、Findings，观察生产行为
- **通过 Blackbox MCP 排查** — 在编码 Agent 中通过 OAuth 直接查询 Session、span 与 trace
- **可选 Slack** — 验证捕获成功后再绑定频道

## Blackbox 不是什么

| 产品 | 适用场景 |
|------|----------|
| **[UI 测试](/zh/ui-testing/)** | 从录制的会话或自然语言提示生成 `@playwright/test` 与零 LLM `e2e` 浏览器测试并校验后端出站请求 |
| **[Lisa](/zh/lisa/)** | 需要 AI QA Agent 按已批准策略评估会话并跟踪告警 |
| **[Arex](/zh/arex/)** | Java 录制 / 回放回归（JVM Agent） |

Blackbox 是 Web 应用与 AI Agent 的**在线会话捕获与审查**路径。Evaluation 消费证据；测试与平台覆盖各自流程。

## 从这里开始

1. **[快速开始](/zh/blackbox/getting-started)。** 在本机启动 Blackbox 可执行文件，或将应用连接到托管云端。
2. **[用编码 Agent 快速开始](/zh/ui-testing/agent-quickstart)。** 按任务类型选择一句话指令（UI 测试、API 追踪或 AI Agent 观测）。
3. **[Blackbox 操作指南](/zh/blackbox/workflows)。** 从采集首条请求到排查故障和分享证据。
4. **[自托管 Blackbox](/zh/blackbox/self-hosting)。** 用同一个可执行文件启动使用 PostgreSQL Catalog 的服务。
5. **[OpenCode 安装](/zh/blackbox/opencode)。** 插件、凭证与排障。
6. **[LangChain 安装](/zh/blackbox/langchain)。** Callback Handler（Python / TypeScript）。
7. **[用编码 Agent 排查](/zh/blackbox/coding-agent-skills)。** 在 Cursor、Claude Code、Codex、OpenCode 中诊断 Session。
8. **[概念](/zh/blackbox/concepts)。** Session 与 observation 形态。
9. **[从录制的会话生成 UI 测试](/zh/ui-testing/from-sessions)。** 将录制的浏览器会话编译为 `@playwright/test` 或 `e2e` 测试并校验后端出站 HTTP 调用。

## 为应用接入埋点 {#instrument-your-app}

- **[使用 OpenTelemetry](/zh/blackbox/instrumentation/#use-opentelemetry)。** 沿用已有 SDK 或 Collector，也可以从对应语言的官方 SDK 或自动埋点开始。
- **[使用 Softprobe SDK 或集成](/zh/blackbox/instrumentation/#browser-and-ai-frameworks)。** 接入浏览器回放和 AI 框架采集，或记录自定义 Agent 与模型观测。

两种方式都通过 OTLP 向 Blackbox 发送数据，可在同一个应用中组合使用。
