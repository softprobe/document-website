---
title: 管理测试凭据
---

# 管理测试凭据

在采集阶段将密码、API 密钥和验证码脱敏为具名敏感槽位，并在测试运行时通过 `SP_SECRET_<SLOT>` 环境变量注入，避免明文凭据进入录制的链路、`.e2e/cache/` 缓存或生成的测试代码。

## 在采集阶段对敏感字段脱敏 {#capture-redaction}

当 `inputCapture` 设为 `"secrets-only"` 时，`@softprobe/web-record` 与 Softprobe 移动端 SDK 会在上报 `softprobe.ui.action` span 前将敏感输入替换为 `{ kind: "secret", slot }` 引用。普通表单字段仍保留输入文本，以便生成的测试直接回放。

默认情况下，`"secrets-only"` 会自动识别密码框、银行卡号、一次性验证码，以及名称、标签或标识符中包含 `token` 或 `secret` 的输入框。

如需为其他自定义字段指定槽位名称，请在初始化 SDK 时传入 `secretSlots`：

```ts
import { RecordSdk } from "@softprobe/web-record";

RecordSdk.init({
	ingestionKey: "spk_REPLACE_WITH_INGESTION_KEY",
	serviceName: "my-web",
	captureSemanticActions: true,
	inputCapture: "secrets-only",
	secretSlots: {
		'input[name="apiKey"]': "API_KEY",
	},
});
```

移动端 SDK 同样支持 `secretSlots` 配置：

- **`@softprobe/react-native`。** 将控件的 `testId`、`accessibilityId`、`name` 或 `label` 映射到槽位名称。
- **Android（`SoftprobeUiActionRecorder`）。** 将视图标识符或 `instrumentEditText` 的 `secretSlot` 参数映射到槽位名称。
- **iOS（`SoftprobeUiActionRecorder`）。** 将控件标识符或 `recordFill` 的 `secretSlot` 参数映射到槽位名称。

完整配置项请参阅 [JavaScript 与 TypeScript SDK 参考](/zh/blackbox/reference/softprobe-js#softprobe-web-record)。

## 常见槽位名称 {#slot-names}

槽位名称按 `SP_SECRET_<SLOT>` 规则对应到运行时环境变量，建议使用大写字母、数字和下划线。

| 槽位名称 | 环境变量 | 常见输入场景 |
|----------|----------|--------------|
| `PASSWORD` | `SP_SECRET_PASSWORD` | 登录或注册密码 |
| `API_KEY` | `SP_SECRET_API_KEY` | API 密钥或客户端令牌 |
| `OTP` | `SP_SECRET_OTP` | 一次性验证码 |
| `TOKEN` | `SP_SECRET_TOKEN` | 个人访问令牌或邀请码 |
| `PIN` | `SP_SECRET_PIN` | 数字 PIN 码 |
| `ADMIN_PASSWORD` | `SP_SECRET_ADMIN_PASSWORD` | 管理员密码 |

## 在测试运行时注入 `SP_SECRET_<SLOT>` {#runtime-injection}

生成的测试会在执行时从环境变量读取凭据，无需把明文密码提交到 Git 仓库。

### Playwright 测试

生成的 Playwright 测试会通过 `process.env.SP_SECRET_<SLOT>` 读取脱敏字段的值。运行测试时与 Blackbox 查询凭据一并传入即可：

```bash
SOFTPROBE_TOKEN="YOUR_BLACKBOX_TOKEN" \
SOFTPROBE_WORKSPACE_ID="YOUR_WORKSPACE_ID" \
SP_SECRET_PASSWORD="YOUR_TEST_PASSWORD" \
SP_SECRET_API_KEY="YOUR_TEST_API_KEY" \
npx playwright test
```

### Maestro 用例

生成的 Maestro YAML 用例会在 `inputText` 步骤中引用 `${SP_SECRET_<SLOT>}`：

```yaml
- tapOn:
    id: "admin_password"
- inputText: ${SP_SECRET_ADMIN_PASSWORD}
```

运行 Maestro 时通过 `--env` 传入变量：

```bash
maestro test \
	--env SP_SECRET_ADMIN_PASSWORD="YOUR_TEST_PASSWORD" \
	.maestro/
```

### 自然语言 `e2e` 与 `@softprobe/e2e/mobile`

在 `agent.act` 测试中，通过 `params` 传入 `secrets.get("<SLOT>")`，`@softprobe/e2e` 会在运行时替换真实值而不会写入 `.e2e/cache/`。在 `e2e.config.ts` 的 `secrets` 配置中读取 `process.env.SP_SECRET_<SLOT>`。

## 在 CI 中注入凭据 {#ci-injection}

将测试凭据保存在 CI 平台的 Secret 存储中，并在测试步骤中作为环境变量注入：

```yaml
- name: Run Playwright UI tests
  env:
    SOFTPROBE_TOKEN: ${{ secrets.SOFTPROBE_TOKEN }}
    SOFTPROBE_WORKSPACE_ID: ${{ secrets.SOFTPROBE_WORKSPACE_ID }}
    SP_SECRET_PASSWORD: ${{ secrets.SP_SECRET_PASSWORD }}
    SP_SECRET_API_KEY: ${{ secrets.SP_SECRET_API_KEY }}
  run: npx playwright test
```

## 旧版 `E2E_SECRET_<SLOT>` 变量说明 {#legacy-env}

早期的 `e2e.config.ts` 示例使用 `requireSecretEnv("SP_SECRET_<SLOT>", "E2E_SECRET_<SLOT>")`，在未设置 `SP_SECRET_<SLOT>` 时回退读取 `E2E_SECRET_<SLOT>`。新生成的 Playwright 与 Maestro 套件直接使用 `SP_SECRET_<SLOT>`，新建测试与 CI 配置请统一使用 `SP_SECRET_<SLOT>`。

## 相关文档 {#related}

- [如何从录制的会话生成 UI 测试](/zh/ui-testing/from-sessions)
- [如何测试 iOS 与 Android 应用](/zh/ui-testing/mobile)
- [如何用 `e2e` 编写自然语言 UI 测试](/zh/ui-testing/natural-language)
