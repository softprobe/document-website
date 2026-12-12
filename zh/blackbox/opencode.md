---
title: OpenCode
---

# OpenCode 安装

通过 `@softprobe/opencode-plugin` 为 [OpenCode](https://opencode.ai) 安装 Softprobe Blackbox。优先使用 Explorer 中的**复制粘贴提示**（见 [快速开始](/zh/blackbox/getting-started)）；本页为完整参考。该提示会要求编码 Agent 直接完成配置步骤，仅在卡住时再查阅文档或检查包 / 二进制。

以下步骤已在 OpenCode 1.19.6 与 `@softprobe/opencode-plugin` 0.2.12 上验证。OpenCode V1 可以加载配置中列出的 npm 包和插件目录中的本地文件。Softprobe 通过 npm 安装。

- 配置文件的位置和合并顺序见 [OpenCode V1 配置指南](https://opencode.ai/v1/docs/config/)。
- npm `plugin` 字段和本地插件目录见 [OpenCode V1 插件指南](https://opencode.ai/v1/docs/plugins/)。

## 1. 启用插件

合并进现有 OpenCode 配置（**JSON 或 JSONC**）。若有项目配置优先用项目文件，否则用全局配置：

| 范围 | 文件 |
|------|------|
| 项目 | `./opencode.json` 或 `./opencode.jsonc` |
| 全局 | `~/.config/opencode/opencode.json` 或 `~/.config/opencode/opencode.jsonc` |

OpenCode 会**合并**各配置源（后出现的源覆盖冲突键）。保留已有键；若已有 `plugin`，把 `@softprobe/opencode-plugin@latest` 追加到该数组。

```json
{
  "experimental": {
    "openTelemetry": true
  },
  "plugin": ["@softprobe/opencode-plugin@latest"]
}
```

OpenCode 启动时会用 Bun 自动安装 npm 插件（缓存于 `~/.cache/opencode/node_modules/`）。改配置后请重启 OpenCode。

## 2. 凭证

在 OpenCode 配置目录创建 `opencode-softprobe.json`（这是 **Softprobe** 凭证文件，不属于 OpenCode schema）：

- 默认：`$XDG_CONFIG_HOME/opencode`（或 `~/.config/opencode`）
- 可用 `OPENCODE_CONFIG_DIR` 覆盖目录

```json
{
  "ingestionKey": "<Ingestion Key>",
  "otlp": {
    "tracesEndpoint": "https://explorer-staging.softprobe.ai/api/thelake/v1/traces",
    "protocol": "http/json"
  },
  "resourceAttributes": { "deployment.environment.name": "staging" }
}
```

| 字段 | 必填 | 含义 |
|------|------|------|
| `ingestionKey` | 是 | Explorer **Settings → Ingestion Keys**（或 `bootstrap_project`）提供的 Workspace Ingestion Key（`spk_…`） |
| `baseUrl` | 否 | 仅为显式 score API 请求选择 API base；不控制 trace 导出 |
| `otlp.tracesEndpoint` | 否 | 完整 OTLP traces URL，按原样使用；省略时使用 production endpoint。`otlp.endpoint` 可设置通用 OTLP base URL，SDK 会追加 `/v1/traces` |
| `otlp.protocol` | 否 | 插件使用 `http/json` 导出，也接受旧版 `http/protobuf` 设置作为别名 |
| `otlp.headers` | 否 | 附加 OTLP request headers，不会发送到 score API |
| `resourceAttributes` | 否 | OpenTelemetry resource attributes，例如 `deployment.environment.name: staging` 与可选的 `agent.name` |
| `environment` | 否 | 写入 span 的部署环境标签 |
| `userId` | 否 | 可选，写入 span 的终端用户 id |

也可通过标准 OTLP 环境变量设置同样的 trace 参数：

```bash
export INGESTION_KEY="spk_…"
export SOFTPROBE_AGENT_NAME="opencode"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://explorer-staging.softprobe.ai/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/json"
export OTEL_RESOURCE_ATTRIBUTES="deployment.environment.name=staging"
```

设置提示会嵌入你的 Workspace Ingestion Key 与上述 URL。不要把凭证提交到源码库。
`opencode-softprobe.json` 中显式配置的字段会覆盖环境变量；文件未配置的字段由环境变量补充。

## 3. 验证

1. **由你**重启 OpenCode（必须，以便插件加载到交互会话中）。重启是用户步骤——粘贴的接入提示不会要求编码 Agent 去重启。
2. 确认已有 Session 被追踪：安装提示会让 OpenCode 执行 `opencode run "What is 1+2?"`，或你自己跑一轮真实对话（若使用工具则带上工具）。
3. 在 Explorer **Sessions** 中查看新 Session（时间范围默认最近 7 天），或在编码 Agent 中调用 Blackbox MCP `search_sessions`。

Session 会自动关联到 Workspace Ingestion Key 所属的工作区；配置可选的 `agent.name`（`SOFTPROBE_AGENT_NAME`）与 `service.name` 后，Explorer 会自动发现对应的 Agent 与服务筛选维度。

## 将 OpenCode V2 工具关联到 REST span {#link-opencode-v2-tools-to-rest-spans}

此示例使用 OpenCode CLI 和插件 API 2.5.1，以及本地构建的 Softprobe `0.2.12` 候选包。上文通过 npm 仓库安装的是已发布的 OpenCode V1 集成。请在 [SDK 候选源码](https://github.com/softprobe/softprobe-js/tree/e4b7f85ec9d6a9c64f568b52b7fbbf964ee7239a) 的根目录中构建并打包两个候选包。

```bash
npm ci
npm run build -w @softprobe/tracing -w @softprobe/opencode-plugin
npm pack -w @softprobe/tracing -w @softprobe/opencode-plugin
```

在 OpenCode 工具项目中同时安装这两个本地包。

```bash
npm install /path/to/softprobe-js/softprobe-tracing-0.2.12.tgz \
  /path/to/softprobe-js/softprobe-opencode-plugin-0.2.12.tgz
```

将已安装的插件包目录加入 `plugins`，并使用上文的凭据配置。[OpenCode V2 插件加载](https://opencode.ai/docs/build/plugins/)

```json
{
  "plugins": ["/path/to/tool-project/node_modules/@softprobe/opencode-plugin"]
}
```

已注册的 [V2 工具](https://opencode.ai/docs/build/plugins/server/#tools) 调用 demo-ota v3.0.0 REST 后端时，将工具的公开执行上下文传给请求头辅助函数。

```ts
import { injectOpenCodeToolHeaders } from "@softprobe/opencode-plugin";

async function execute(input, context) {
  const response = await fetch(new URL("/api/flights/search", travelApiUrl), {
    method: "POST",
    headers: injectOpenCodeToolHeaders(context, { "content-type": "application/json" }),
    body: JSON.stringify(input),
    signal: context.signal,
  });
  return { content: await response.text() };
}
```

完成搜索、预订、支付出票和订单查询。在已写入的会话中，确认每个 Java REST span 都以相应的工具 span 为父 span，并检查请求体和响应体。再检查模型输入输出、提供商返回的可见推理，以及独立的出票事件。[V2 行程验证](https://github.com/softprobe/dev/issues/517#issuecomment-7658327722) · [Java Collector 示例](https://github.com/softprobe/blackbox/tree/fb389e7a2e2a76abb5a8f192933c33b695dc639a/examples/ingestion/java-http2)

## 会追踪什么

- 用户轮次（`opencode.turn` / agent）及提示文本
- 模型生成（补全、用量、成本）
- 工具执行（参数与结果）
- 重试、推理、压缩事件
- 失败步骤与 session 错误 / 中止
- 子 Agent（`task`）工作嵌在父轮次下（同一产品 session id；
  在关联明确时，span 父级指向派发该 task 的节点）

## 排障

| 现象 | 检查 |
|------|------|
| 没有 Session | `opencode.json` / `opencode.jsonc` 中已列出插件，`experimental.openTelemetry` 为 true，已重启 OpenCode，并执行了 `opencode run "What is 1+2?"` 或一轮真实对话 |
| 鉴权 / 接入错误 | `ingestionKey` 或标准 OTLP `Authorization` header 与当前有效的工作区接入密钥一致；轮换 key 后已更新配置 |
| 改错 OpenCode 配置文件 | 编辑项目或 `~/.config/opencode` 下实际使用的 `opencode.json` 或 `opencode.jsonc`。[OpenCode V1 配置指南](https://opencode.ai/v1/docs/config/) |
| Softprobe 凭证路径不对 | 确认 `~/.config/opencode/opencode-softprobe.json`（或 `OPENCODE_CONFIG_DIR`）；文件中显式设置的字段覆盖环境变量，未设置的字段从环境变量读取 |
| 追踪不完整 | 确保进程存活足够久以 flush；无服务器 / 短生命周期主机可能需要显式 flush |

包来源：[`@softprobe/opencode-plugin`](https://www.npmjs.com/package/@softprobe/opencode-plugin)。

## 插件参考 {#plugin-reference}

插件将编码 Agent 的对话轮次、模型生成、工具调用和子任务发送给 Blackbox。

[Node.js 环境变量](/zh/blackbox/reference/nodejs-environment)
