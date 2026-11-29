---
title: 如何测试 iOS 与 Android 应用
---

# 如何测试 iOS 与 Android 应用

自动化运行 iOS 与 Android 移动端 UI 测试，并按需检查后端向外部服务发出的请求。运行器可以在 CI 中回放缓存的 `agent.act` 步骤。编码 Agent 也可以通过 Blackbox MCP 使用录制的移动端动作编写 `@softprobe/e2e/mobile` 或 Maestro 测试。

首次运行移动端测试，可以先[在机票应用中完成预订](/zh/ui-testing/mobile-first-test)。下方已验证的 Travel OTA 示例展示了如何增加可选的后端检查和会话采集，邀请应用示例则用另一个应用说明相同配置。

两条移动端采集路径都可以将 `softprobe.ui.action` span 导出到已配置的接收端。宿主机采集记录测试引擎驱动的动作。应用内 SDK 路径还可以采集手动测试或真实用户会话；示例中需要为特定操作和控件接入采集。后端断言需要关联的后端跟踪。请参阅[如何选择采集路径](/zh/ui-testing/frontend-instrumentation)。

<video controls playsinline muted preload="metadata" style="width: 100%; max-width: 820px; border-radius: 8px; margin: 16px 0;" src="/videos/mobile-ui-testing.mp4"></video>

## 选择移动端工作流 {#choose-workflow}

- **使用 AI 辅助操作编写测试：**[使用测试引擎](/zh/ui-testing/mobile#path-1)。示例使用设备或模拟器并包含后端检查；应用需要能够接收代理地址。
- **从手动操作生成测试：**请开发人员[接入应用内采集](/zh/ui-testing/mobile#path-2)，录制会话，再[让编码 Agent 编写测试草稿](/zh/ui-testing/mobile#generate-from-sessions)。请在自己的应用上审查并运行草稿。

检查后端请求需要后端跟踪。下方示例用于说明接入方式，请根据你的应用和测试环境调整。

## 在 Android 上采集 Travel OTA 会话 {#travel-ota-capture}

[第一个移动端预订测试](/zh/ui-testing/mobile-first-test)仍然只检查 UI。如需检查后端请求，并根据录制的动作编写另一个测试，请使用路径 1、原生 Android 调试版应用、本地 Explorer/TheLake，以及连接到同一纯 Java 后端容器的官方 OpenTelemetry OBI 1.0.0。调试版应用可通过启动参数接收宿主机代理地址；无需在应用或后端镜像中添加采集 SDK。

在 Android 15（API 35）模拟器上，`softprobeMobile` 宿主机采集保存了这次预订的 11 个 `host_agent` 动作。`get_session_semantic_actions` 将航班搜索、预订和付款动作关联到跟踪数据。OBI 将 span 发送到本地接收端后，`trace.outboundHttp` 验证了已持久化的 `POST /api/flights/search` 服务端 span，以及状态成功的下游 `/airshopping` 请求。编码 Agent 根据采集的动作时间线编写了确定性测试；测试 14 个步骤全部通过，模型调用和 token 数均为零。

此示例验证请求关联和 HTTP 状态。OBI 未启用请求体采集，因此不会验证请求或响应正文。持久化会话和后端 span 需要配置接收端与后端跟踪；上方链接的 UI-only 首次测试不需要这些配置。目前仅在原生 Android 上验证了此采集流程。

## 选择采集路径 {#choose-path}

根据移动应用的构建方式与运行环境选择采集路径：

| 对比维度 | 路径 1，零 SDK `agent.act` + 代理模式 | 路径 2，OpenTelemetry SDK 扩展 + 会话模式 |
|----------|---------------------------------------|-------------------------------------------|
| **客户端代码改动** | 不需要 SDK。使用代理检查后端时，应用必须能够在启动时接收代理地址。 | 在应用现有的 OpenTelemetry SDK 上注册 Softprobe `SpanProcessor` 以及 UI 与 HTTP 扩展。 |
| **`softprobeMobile` 关联配置** | `correlation: { mode: "proxy", upstreamOrigin }` | `correlation: { mode: "session" }` |
| **链路与会话透传方式** | 宿主机本地反向代理为经过代理的请求注入 W3C `traceparent` 与 `baggage` 请求头。 | 应用内的 `fetch`、`OkHttp` 或 `URLSession` 插件直接注入 W3C `traceparent` 与 `baggage` 请求头。 |
| **动作采集位置** | 在受支持的设备或模拟器上，由宿主机引擎驱动测试时采集。 | 在已接入 SDK 的应用中采集，包括手动 QA 或真实用户会话。 |
| **UI 动作采集精度** | 通过 ADB UiAutomator 与 XCTest 对比系统无障碍树，导出 `sp.ui.action.capture_source: "host_agent"`。 | 在应用进程内直接读取 React Native、Android `View` 与 iOS 控件信息，导出 `sp.ui.action.capture_source: "otel_sdk"`。 |

如果应用可以使用启动时传入的代理地址，可以从路径 1 开始。如果需要在应用内采集动作，包括手动 QA 会话，请选择路径 2。

## 使用路径 1 测试无需接入 SDK 的应用 {#path-1}

此示例以 Android 为例，假设你有能够在启动时接收代理地址的应用构建、设备或模拟器，以及隔离的测试后端。示例中的后端断言还需要后端跟踪、已配置的 Blackbox 接收端和密钥。请将邀请应用、凭据与测试数据替换为自己的内容。

### 安装宿主机依赖 {#path-1-install}

在 Node.js 22.13 及以上环境中，安装 `@softprobe/e2e`、`e2e`、`@e2e-dev/mobile`、`zod`，以及首次录制步骤所需的 AI SDK 模型包（例如 `@ai-sdk/openai`）：

```bash
npm install -D @softprobe/e2e e2e@0.25.0 @e2e-dev/mobile@0.12.9 @ai-sdk/openai zod
```

启动一台可通过 `adb devices` 识别的 Android 模拟器，或在 macOS 上启动可通过 `xcrun simctl list devices booted` 识别的 iOS 模拟器。使用工作区 Ingestion Key 在后端导出 OpenTelemetry HTTP span 或挂载官方 OpenTelemetry OBI，具体配置见[快速开始](/zh/blackbox/getting-started)。

### 以代理模式配置 `softprobeMobile` {#path-1-config}

创建 `e2e.config.ts`。将 `correlation.mode` 设为 `"proxy"` 并填写后端地址 `upstreamOrigin`。本地录制时将模型与 `mobileTools(androidEngine)` 一并传入以生成 `.e2e/cache/`。CI 运行时切换为 `softprobeCachedAgent()` 与 `"read-only"` 缓存模式，实现零模型调用：

```ts
import { openai } from "@ai-sdk/openai";
import type { E2EConfig } from "e2e";
import {
	mobileTools,
	softprobeCachedAgent,
	softprobeMobile,
	softprobeReporter,
} from "@softprobe/e2e/mobile";

function requireSecretEnv(primaryEnv: string, fallbackEnv: string): string {
	const value = process.env[primaryEnv] ?? process.env[fallbackEnv];
	if (!value || value.trim() === "") {
		throw new Error(
			`Missing required secret environment variable: ${primaryEnv}`,
		);
	}
	return value;
}

const isCi = Boolean(process.env.CI);

const androidEngine = softprobeMobile({
	platform: "android",
	device: process.env.SP_ANDROID_ADB_TARGET ?? process.env.ANDROID_SERIAL,
	sink: {
		kind: "blackbox",
		endpoint:
			process.env.SOFTPROBE_SINK_ENDPOINT ??
			"https://explorer.softprobe.ai/api/thelake",
		softprobeApiKey: process.env.SOFTPROBE_API_KEY,
	},
	correlation: {
		mode: "proxy",
		upstreamOrigin:
			process.env.API_UPSTREAM_ORIGIN ?? "http://127.0.0.1:8080",
	},
});

export default {
	projectId: "acme-mobile-ui-tests",
	workers: 1,
	retries: 0,
	tests: "tests/**/*.e2e.ts",
	cache: {
		dir: ".e2e/cache",
		mode: isCi ? "read-only" : "read-write",
	},
	secrets: {
		ADMIN_PASSWORD: () =>
			requireSecretEnv(
				"SP_SECRET_ADMIN_PASSWORD",
				"E2E_SECRET_ADMIN_PASSWORD",
			),
	},
	agents: {
		default: isCi
			? softprobeCachedAgent()
			: {
					model: openai("gpt-5.4-mini"),
					tools: mobileTools(androidEngine),
				},
	},
	targets: [
		{
			name: "android",
			engine: androidEngine,
			app: {
				bundleId: "com.acme.invite",
				appPath: process.env.ANDROID_APK_PATH,
			},
		},
	],
	reporters: ["list", softprobeReporter()],
} satisfies E2EConfig;
```

每次执行测试时，`softprobeMobile` 都会在宿主机 `127.0.0.1` 上启动临时 HTTP 反向代理，并通过 `app.launchArguments` 将代理地址传入客户端：

- 在 Android 上，只要未设置 `correlation.adbReverse: false`，`softprobeMobile` 就会自动执行 `adb reverse tcp:<port> tcp:<port>`，并在启动参数中追加 `--es api_base_url http://127.0.0.1:<port>`。如果客户端 `Activity` 读取其他 Intent Extra 键名，可设置 `correlation.launchArgKey`。
- 在 iOS 模拟器上，`softprobeMobile` 会向进程启动参数追加 `-API_BASE_URL http://127.0.0.1:<port>`，客户端可通过 `UserDefaults.standard.string(forKey: "API_BASE_URL")` 直接读取。如需自定义启动参数名，可设置 `correlation.launchArgKey`。

代理使用明文 HTTP，Android 和 iOS 的安全设置可能会阻止连接。请仅在测试版应用中允许此本地连接，并使用测试凭据；不要在生产环境中启用明文传输。

### 编写带后端链路断言的 `agent.act` 测试 {#path-1-test}

请根据你的应用和隔离的测试后端调整此示意示例。每次运行前，确保 `ada@example.com` 没有待处理邀请，并将 `existing@example.com` 设为已有成员。本地运行和回放之间只重置这些测试数据。创建 `tests/invite-mobile.e2e.ts`。从 `@softprobe/e2e/mobile` 导入 `{ describe, expect, secrets, test }`，在每个 `agent.act` 步骤后校验可见界面文本，并通过 `trace.outboundHttp` 与 `trace.expectNoOutboundHttp` 断言后端出站请求：

```ts
import { z } from "zod";
import { describe, expect, secrets, test } from "@softprobe/e2e/mobile";

const EmailPayloadSchema = z.object({
	to: z.string().email(),
});

describe("Mobile team invitations", () => {
	test("queues an invite and sends one downstream email request", async ({
		app,
		agent,
		screen,
		trace,
	}) => {
		await app.open();

		await agent.act(
			"fill {email} into Teammate email, fill {password} into Admin password, and tap Send invite",
			{
				params: {
					email: "ada@example.com",
					password: secrets.get("ADMIN_PASSWORD"),
				},
			},
		);

		await expect(
			screen.getByText("Invitation queued for ada@example.com"),
		).toBeVisible();

		const outbound = await trace.outboundHttp({
			triggeredBy: { method: "POST", path: "/api/invites" },
			method: "POST",
			url: /\/v1\/email\/send$/,
			status: 200,
		});

		expect(EmailPayloadSchema.parse(outbound.request.json)).toEqual({
			to: "ada@example.com",
		});
	});

	test("sends no downstream email when POST /api/invites returns 409", async ({
		app,
		agent,
		screen,
		trace,
	}) => {
		await app.open();

		await agent.act(
			"fill {email} into Teammate email, fill {password} into Admin password, and tap Send invite",
			{
				params: {
					email: "existing@example.com",
					password: secrets.get("ADMIN_PASSWORD"),
				},
			},
		);

		await expect(
			screen.getByText("Error: Already a member"),
		).toBeVisible();

		await trace.expectNoOutboundHttp({
			triggeredBy: { method: "POST", path: "/api/invites" },
		});
	});
});
```

传入 `secrets.get("ADMIN_PASSWORD")` 仅在执行瞬间注入真实密码。磁盘上的 `.e2e/cache/*.json` 与上报到 Blackbox 的 `softprobe.ui.action` span 只保存 `{ kind: "secret", slot: "ADMIN_PASSWORD" }`，不会落盘或上传明文凭据。

### 本地录制一次并在 CI 零 LLM 回放 {#path-1-replay}

1. 在本地携带模型 API Key 运行一次，生成 `.e2e/cache/<sha256>.json` 并将 `softprobe.ui.action` span 导出到 Blackbox：

	```bash
	E2E_TELEMETRY_DISABLED=1 \
	OPENAI_API_KEY="sk-..." \
	SOFTPROBE_API_KEY="YOUR_SOFTPROBE_API_KEY" \
	SP_SECRET_ADMIN_PASSWORD="YOUR_TEST_PASSWORD" \
	npx e2e run
	```

2. 设置 `CI=true` 并移除 `OPENAI_API_KEY` 再次运行，验证确定性的零 LLM 回放：

	```bash
	CI=true \
	E2E_TELEMETRY_DISABLED=1 \
	SOFTPROBE_API_KEY="YOUR_SOFTPROBE_API_KEY" \
	SP_SECRET_ADMIN_PASSWORD="YOUR_TEST_PASSWORD" \
	npx e2e run
	```

3. 检查 `.e2e/report.json` 中的 `"modelTokens": 0`，随后将 `tests/` 与 `.e2e/cache/` 一并提交到 Git。

## 在路径 2 中通过 OpenTelemetry 插桩移动应用 {#path-2}

路径 2 为 React Native、原生 Android 与原生 iOS 提供基于官方 CNCF OpenTelemetry SDK 的轻量扩展。所有扩展都会自动为 span 写入 `sp.session.id` 与 `session.id`，在出站 HTTP 请求上注入 W3C `traceparent` 与 `baggage`（`sp.session.id`），并导出带 `sp.ui.action.capture_source: "otel_sdk"` 标记的 `softprobe.ui.action` span。

### React Native 与 Expo {#path-2-react-native}

安装 `@softprobe/react-native`、`@opentelemetry/api` 与 `@opentelemetry/sdk-trace-base`：

```bash
npm install @softprobe/react-native @opentelemetry/api @opentelemetry/sdk-trace-base
```

如果应用已经初始化了 `BasicTracerProvider` 或 `WebTracerProvider`，调用 `installSoftprobeReactNative` 即可复用现有 Provider 与导出器：

```ts
import { BasicTracerProvider } from "@opentelemetry/sdk-trace-base";
import { installSoftprobeReactNative } from "@softprobe/react-native";

const tracerProvider = new BasicTracerProvider({
	spanProcessors: [yourExistingSpanProcessor],
});

export const softprobe = installSoftprobeReactNative({
	tracerProvider,
	platform: "android",
	serviceName: "acme-mobile",
	launchArguments: initialProps,
	apiOrigins: ["https://api.acme.com"],
	inputCapture: "secrets-only",
	secretSlots: {
		admin_password: "ADMIN_PASSWORD",
	},
});
```

如果应用尚未配置 OpenTelemetry Provider，可调用 `initSoftprobeReactNative` 自动创建带内置 OTLP HTTP JSON 导出器的 `BasicTracerProvider`：

```ts
import { initSoftprobeReactNative } from "@softprobe/react-native";

export const softprobe = initSoftprobeReactNative({
	endpoint: "https://explorer.softprobe.ai/api/thelake",
	ingestionKey: process.env.EXPO_PUBLIC_SOFTPROBE_KEY,
	platform: "ios",
	serviceName: "acme-mobile",
	launchArguments: initialProps,
	apiOrigins: ["https://api.acme.com"],
	inputCapture: "secrets-only",
});
```

通过 `softprobe.actions` 记录路由切换、文本输入与点击事件：

```ts
softprobe.actions.onNavigationRouteChange("TeamInvite");

softprobe.actions.recordFill(
	{ testId: "email_input", role: "textbox", label: "Teammate email" },
	email,
);

softprobe.actions.recordFill(
	{ testId: "admin_password", role: "textbox", label: "Admin password" },
	password,
	{ secureTextEntry: true },
);

softprobe.actions.recordTap({
	testId: "send_invite_button",
	role: "button",
	name: "Send invite",
});
```

当 `secureTextEntry` 为 `true`、`target.inputPurpose` 为 `"password"` 或 `"one-time-code"`，或者目标控件命中 `secretSlots` 映射时，`recordFill` 只会导出 `{ kind: "secret", slot }`，明文内容不会离开设备。

### 原生 Android 与 OpenTelemetry Java {#path-2-android}

在工程中引入 `ai.softprobe:softprobe-otel-android:0.1.0`，配合 `io.opentelemetry:opentelemetry-sdk`（或 `io.opentelemetry.android:android-agent`）与 `com.squareup.okhttp3:okhttp` 使用。

在 `SdkTracerProvider` 上注册 `SoftprobeAndroidSpanProcessor`，初始化 `SoftprobeUiActionRecorder`，并将 `SoftprobeOkHttpInterceptor` 挂载到 `OkHttpClient`：

```kotlin
import ai.softprobe.otel.android.SoftprobeAndroidSpanProcessor
import ai.softprobe.otel.android.SoftprobeOkHttpInterceptor
import ai.softprobe.otel.android.SoftprobeOtlpHttpJsonSpanExporter
import ai.softprobe.otel.android.SoftprobeUiActionRecorder
import io.opentelemetry.sdk.OpenTelemetrySdk
import io.opentelemetry.sdk.trace.SdkTracerProvider
import io.opentelemetry.sdk.trace.export.BatchSpanProcessor
import okhttp3.OkHttpClient

val spanProcessor = SoftprobeAndroidSpanProcessor.builder()
	.setIntent(intent)
	.setServiceName("acme-android")
	.build()

val exporter = SoftprobeOtlpHttpJsonSpanExporter.builder()
	.setEndpoint("https://explorer.softprobe.ai/api/thelake")
	.setIngestionKey(BuildConfig.INGESTION_KEY)
	.setServiceName("acme-android")
	.build()

val tracerProvider = SdkTracerProvider.builder()
	.addSpanProcessor(spanProcessor)
	.addSpanProcessor(BatchSpanProcessor.builder(exporter).build())
	.build()

val openTelemetry = OpenTelemetrySdk.builder()
	.setTracerProvider(tracerProvider)
	.build()

val tracer = openTelemetry.getTracer("com.acme.invite")

val uiRecorder = SoftprobeUiActionRecorder.builder(tracer)
	.setInitialRoute("/invite")
	.setInputCaptureMode(SoftprobeUiActionRecorder.InputCaptureMode.SECRETS_ONLY)
	.putSecretSlot("admin_password", "ADMIN_PASSWORD")
	.build()

val okHttpClient = OkHttpClient.Builder()
	.addInterceptor(
		SoftprobeOkHttpInterceptor(tracer, spanProcessor::getSessionId, uiRecorder),
	)
	.build()

uiRecorder.instrumentEditText(emailEditText, null)
uiRecorder.instrumentEditText(passwordEditText, "ADMIN_PASSWORD")
uiRecorder.instrumentClickView(sendInviteButton) {
	submitInvite(okHttpClient)
}
```

当测试由 `softprobeMobile` 启动时，`SoftprobeAndroidSpanProcessor` 会自动从 `Intent` Extra 中读取 `sp_session_id`。在手动 QA 或生产环境中则自动生成会话 ID。`SoftprobeUiActionRecorder` 会自动识别 `TYPE_TEXT_VARIATION_PASSWORD`、`TYPE_NUMBER_VARIATION_PASSWORD` 等 Android 密码 `InputType` 标记，在导出前将输入值替换为 `{ kind: "secret", slot }`。

### 原生 iOS 与 OpenTelemetry Swift {#path-2-ios}

添加 `SoftprobeOtelSwift` Swift Package，配合 `open-telemetry/opentelemetry-swift`（`OpenTelemetryApi`、`OpenTelemetrySdk` 与 `URLSessionInstrumentation`）使用。

在 `TracerProviderBuilder` 上注册 `SoftprobeSwiftSpanProcessor`，创建 `SoftprobeUiActionRecorder`，并启用 `SoftprobeURLSessionInstrumentation`：

```swift
import Foundation
import OpenTelemetryApi
import OpenTelemetrySdk
import SoftprobeOtelSwift

let spanProcessor = SoftprobeSwiftSpanProcessor(
	serviceName: "acme-ios",
	arguments: ProcessInfo.processInfo.arguments
)

let tracerProvider = TracerProviderBuilder()
	.add(spanProcessor: spanProcessor)
	.add(spanProcessor: yourOtlpSpanProcessor)
	.build()

OpenTelemetry.registerTracerProvider(tracerProvider: tracerProvider)
let tracer = tracerProvider.get(instrumentationName: "com.acme.invite")

let uiRecorder = SoftprobeUiActionRecorder(
	tracer: { tracer },
	initialRoute: "/invite",
	inputCapture: .secretsOnly,
	secretSlots: ["admin_password": "ADMIN_PASSWORD"]
)

let urlSessionInstrumentation = SoftprobeURLSessionInstrumentation.install(
	sessionIdProvider: { spanProcessor.getSessionId() },
	actionRecorder: uiRecorder
)

uiRecorder.recordFill(
	target: SoftprobeSemanticTarget(
		testId: "email_input",
		role: "textbox",
		label: "Teammate email"
	),
	rawValue: email
)

uiRecorder.recordFill(
	target: SoftprobeSemanticTarget(
		testId: "admin_password",
		role: "textbox",
		label: "Admin password"
	),
	rawValue: password,
	isSecureTextEntry: true,
	secretSlot: "ADMIN_PASSWORD"
)

uiRecorder.recordTap(
	target: SoftprobeSemanticTarget(
		testId: "send_invite_button",
		role: "button",
		name: "Send invite"
	)
)
```

在 `softprobeMobile` 启动应用时，`SoftprobeSwiftSpanProcessor` 会从 `ProcessInfo.processInfo.arguments` 中提取 `-spSessionId`，为所有 span 写入 `sp.session.id` 与 `session.id`，并通过 `SoftprobeURLSessionInstrumentation` 自动注入 `traceparent` 与 `baggage` 请求头，同时在导出前脱敏鉴权与 Cookie 请求头。

### 在 `e2e.config.ts` 中使用会话模式关联路径 2 应用 {#path-2-session-mode}

使用 `@softprobe/e2e/mobile` 驱动已接入路径 2 的客户端时，配置 `correlation: { mode: "session" }` 与 `captureActions: false`，由客户端内的 OpenTelemetry SDK 负责动作采集与链路透传，无需启动本地代理：

```ts
const iosEngine = softprobeMobile({
	platform: "ios",
	captureActions: false,
	correlation: {
		mode: "session",
	},
	sink: {
		kind: "blackbox",
		endpoint:
			process.env.SOFTPROBE_SINK_ENDPOINT ??
			"https://explorer.softprobe.ai/api/thelake",
		softprobeApiKey: process.env.SOFTPROBE_API_KEY,
	},
});
```

在 `"session"` 模式下，`softprobeMobile` 会在启动 Android 应用时注入 `--es sp_session_id <sessionId>`，在启动 iOS 应用时注入 `-spSessionId <sessionId>`，随后直接从 Blackbox 会话 span 中解析并校验 `trace.outboundHttp` 与 `trace.expectNoOutboundHttp`。

## 使用 Blackbox MCP 生成移动端测试 {#generate-from-sessions}

手动录制会话时，可以这样分工：

1. 开发人员在测试构建中[接入动作采集并配置导出](#path-2)。
2. 测试人员在该构建中操作目标流程，在 Explorer 中找到会话并复制 ID；会话需要包含录制的 UI 动作。
3. [连接 Blackbox MCP](/zh/blackbox/coding-agent-skills)，将会话 ID 和提示词交给编码 Agent，再审查并运行生成的草稿。

[`@softprobe/e2e/mobile` 示例](#generate-e2e-mobile)包含后端检查；[Maestro 示例](#generate-maestro)侧重移动端 UI。

编码 Agent 可以使用路径 1 或路径 2 采集的、包含 `softprobe.ui.action` span 的移动端会话来编写测试草稿。请先审查并运行生成的测试，再依赖其结果。打开 [Softprobe Explorer](https://explorer.softprobe.ai) 的 **Sessions** 页面复制目标 `session_id`，或直接让编码 Agent 调用 `search_sessions` 检索会话。

在 OpenCode、Claude Code、Cursor、Codex 或 Antigravity 中连接 [Blackbox MCP](/zh/blackbox/coding-agent-skills) 后，编码 Agent 会调用 `get_session_semantic_actions` 读取紧凑的移动端语义动作时间线，并调用 `get_trace` 检查下游后端 HTTP 消息体，在生成代码前自动剔除探索性滑动与带 `[non-interactive]` 标记的无效点击。

### 生成基于定位器的 `@softprobe/e2e/mobile` 套件 {#generate-e2e-mobile}

让编码 Agent 检查录制好的移动端会话并生成基于定位器的 `@softprobe/e2e/mobile` 测试：

```text
使用 Blackbox 的 get_session_semantic_actions 查看会话 sp-ios-...，
调用 get_trace 检查邀请接口链路，剔除探索性滑动与非交互点击，
为包名 "com.acme.invite" 在 ./mobile-e2e/tests/recorded-invite.e2e.ts 中
编写使用 { app, screen, device, trace } 的确定性 @softprobe/e2e/mobile 测试。
```

例如，编码 Agent 可以编写直接调用 `{ app, screen, device, trace }` 的测试草稿：

```ts
import { z } from "zod";
import { describe, expect, secrets, test } from "@softprobe/e2e/mobile";

const EmailPayloadSchema = z.object({
	to: z.string().email(),
});

describe("Recorded mobile team invite", () => {
	test("sends an invitation and verifies the downstream email call", async ({
		app,
		screen,
		device,
		trace,
	}) => {
		await app.open();
		expect((await device.foregroundApp()).bundleId).toBe("com.acme.invite");

		await screen.getByTestId("email_input").fill("ada@example.com");
		await screen
			.getByTestId("admin_password")
			.fill(secrets.get("ADMIN_PASSWORD"));
		await screen.getByRole("button", { name: "Send invite" }).tap();

		await expect(
			screen.getByText("Invitation queued for ada@example.com"),
		).toBeVisible();

		const outbound = await trace.outboundHttp({
			triggeredBy: { method: "POST", path: "/api/invites" },
			method: "POST",
			url: /\/v1\/email\/send$/,
			status: 200,
		});

		expect(EmailPayloadSchema.parse(outbound.request.json)).toEqual({
			to: "ada@example.com",
		});
	});
});
```

此示例直接调用 `{ app, screen, device, trace }`，不使用 `agent.act`，因此运行这些步骤无需调用模型、模型 API Key 或 `.e2e/cache/` 缓存文件。生成测试仍需要编码 Agent；请审查生成的测试，并在自己的应用上运行：

```bash
cd ./mobile-e2e
E2E_TELEMETRY_DISABLED=1 \
SOFTPROBE_API_KEY="YOUR_SOFTPROBE_API_KEY" \
SP_SECRET_ADMIN_PASSWORD="YOUR_TEST_PASSWORD" \
npx e2e run
```

### 生成 Maestro YAML 流程 {#generate-maestro}

如需从同一条会话生成仅校验客户端界面的 Maestro 流程，可让编码 Agent 写出 `.maestro/*.yaml`：

```text
使用 Blackbox 的 get_session_semantic_actions 查看会话 sp-ios-...，
剔除探索性滑动与非交互点击，将敏感槽位保留为 ${SP_SECRET_<SLOT>} 环境变量，
为 appId "com.acme.invite" 编写 .maestro/team-invite.yaml 流程文件。
```

编码 Agent 会生成 `.maestro/team-invite.yaml`：

```yaml
appId: com.acme.invite
---
- launchApp
- tapOn:
    id: "email_input"
- inputText: "ada@example.com"
- tapOn:
    id: "admin_password"
- inputText: ${SP_SECRET_ADMIN_PASSWORD}
- hideKeyboard
- tapOn: "Send invite"
- assertVisible: "Invitation queued for ada@example.com"
```

通过 `--env` 注入捕获的敏感槽位并运行 Maestro 流程：

```bash
maestro test \
	--env SP_SECRET_ADMIN_PASSWORD="YOUR_TEST_PASSWORD" \
	.maestro/
```

## 相关文档 {#related}

- [如何从录制的会话生成 UI 测试](/zh/ui-testing/from-sessions)
- [如何用 `e2e` 编写自然语言 UI 测试](/zh/ui-testing/natural-language)
- [`@softprobe/e2e/mobile` 参考](/zh/blackbox/reference/softprobe-js#softprobe-e2e-mobile)
- [`@softprobe/react-native` 参考](/zh/blackbox/reference/softprobe-js#softprobe-react-native)
