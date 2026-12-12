---
title: Softprobe Python SDK
---

# Softprobe Python SDK

在 Python Agent 中用 `softprobe` 记录模型生成、工具调用和自定义步骤。SDK 通过 OpenTelemetry 和 OTLP 将这些数据发送给 Blackbox。已有 OpenTelemetry 配置的应用也可以[直接使用现有 SDK 或 Collector](/zh/blackbox/instrumentation/python)。

## 安装 {#installation}

```bash
pip install softprobe
```

使用 OpenAI 包装器时安装 `softprobe[openai]`，使用 LangChain 或 LangGraph 时安装 `softprobe[langchain]`。

## 记录 Agent 步骤 {#softprobeclient}

按[部署方式配置 OTLP 地址与采集密钥](/zh/blackbox/configuration#send-telemetry)。用 `SoftprobeClient.from_env()` 读取配置，再为同一次对话重复使用已有的会话 ID。

```python
from softprobe import SoftprobeClient

client = SoftprobeClient.from_env(service_name="my-agent")

with client.observation(name="agent", as_type="agent", session_id="thread-1") as agent:
    with client.generation(
        name="llm-call",
        parent=agent,
        model="gpt-4o-mini",
        provider="openai",
        input={"messages": [{"role": "user", "content": "hi"}]},
        output={"content": "hello"},
    ):
        pass

client.force_flush()
```

在 [Explorer 的 Sessions](/zh/blackbox/query/explorer) 中打开 `thread-1`，查看 Agent 步骤与模型输入输出。应用中可将示例里的模型输入和输出换成实际调用结果。

## 接入 AI 框架

- **OpenAI 与 Gemini。** 用 `observe_openai()` 包装 OpenAI 兼容客户端，采集生成过程。[包装器用法（英文）](/en/blackbox/reference/softprobe-py#openai-and-gemini-softprobe-openai)
- **LangChain 与 LangGraph。** 用自动埋点或 `CallbackHandler` 采集运行、模型与工具调用。[接入指南](/zh/blackbox/langchain)

Python LangGraph Travel OTA 的部署适配器在工作线程中调用同步的 `observe_openai()`，并通过 `start_observation()` 记录自定义审核步骤。OpenAI 兼容与 Gemini 兼容测试接口均完成浏览器、Agent 与 C++ REST 服务的完整流程。已存储的数据包含模型和工具的输入输出、使用量、支付与出票。[已存储的会话和版本](https://github.com/softprobe/dev/issues/516#issuecomment-7660405639)

完整的参数、上下文传递和评分方法见 [Python SDK API 参考（英文）](/en/blackbox/reference/softprobe-py)。
