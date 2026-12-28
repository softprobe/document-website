---
title: 使用 sp inject 模拟 Java 依赖的响应
---

# 使用 sp inject 模拟 Java 依赖的响应

测试应用如何处理航司接口报错或支付被拒。测试在 Node.js 中指定依赖的响应。应用仍会执行控制器逻辑、转换数据并写入数据库。回执说明 Java HTTP 客户端实际收到了什么。请单独验证应用的处理结果。

## 准备隔离测试环境

在测试环境中部署[支持 Arex 注入的 Blackbox](https://github.com/softprobe/blackbox/blob/main/docs/injection.md)，并配置允许注入的操作目录。使用模拟数据，禁止应用访问公网供应商。不要将测试凭据写入浏览器请求、启动参数或报告。

- **测试进程**。将 `SP_API_URL` 设为 Blackbox API 地址，将 `SP_TOKEN` 设为驱动凭据。将 `OTA_BASE_URL` 设为应用的源地址，不含路径。
- **Java 服务**。使用 `-javaagent:/opt/inject/sp-agent.jar` 挂载探针。设置 `SP_APP_ID`，将 `SP_API_URL` 指向同一个 Blackbox 监听端口，并通过 `SP_INGESTION_KEY` 提供单独的探针凭据。等探针上报支持的客户端后再开始测试。

在支持实时注入的 Java 探针正式发布前，请使用 [Blackbox 测试脚本](https://github.com/softprobe/blackbox/blob/f4a46848171b8f99023bcff03da4dad65855a5fb/tests/arex_hosted/download-agent.sh)指定的 CI 构建。该脚本会下载 JAR 并校验 SHA-256。使用终端和 MCP 示例前，运行 `sp inject --help` 确认 CLI 支持该命令。

## 安装 Playwright 驱动

在可信的 TypeScript 测试项目中，使用 Node.js 24.15 或更高版本执行以下命令。三个 Softprobe 包使用同一版本。

```sh
npm install --save-dev --save-exact @softprobe/injection@0.4.0 \
  @softprobe/e2e@0.4.0 @softprobe/tracing@0.4.0 \
  @playwright/test@1.66.1 @types/node@24
npx playwright install --only-shell chromium
```

将 `search.spec.ts` 纳入项目的 `tsconfig.json` 并使用静态导入。测试进程在第一次操作前检查测试代码。提交锁文件，后续安装使用 `npm ci`。

## 在 Playwright 中验证搜索失败

以下示例要求经典旅行应用的操作目录中包含航班搜索。保存为 `search.spec.ts`。测试在发出请求前绑定浏览器上下文，API 调用和浏览器操作共用测试会话。

```ts
import { test, expect } from "@playwright/test";
import { inject } from "@softprobe/injection/playwright";

test.use({ serviceWorkers: "block" });
test("a rejected airline search reaches the application", async ({ context }) => {
  const baseURL = process.env.OTA_BASE_URL!;
  const { operations } = await inject.inspect({ baseURL });
  const search = operations.find(op => op.operation === "search");
  if (!search) throw new Error("Missing search operation");
  const run = await inject.start({
    baseURL, context, targets: { search },
    handle: ctx => ctx.reply(401, { error: "Unauthorized" }),
  });
  try {
    const response = await run.post(search.entry, {
      fromCity: "LHR", toCity: "CDG", tripType: "ONE_WAY",
      departureDate: new Date(Date.now() + 86400000).toISOString().slice(0, 10),
      cabinClass: "ECONOMY", passengerInfo: { adults: 1, children: 0, infants: 0 },
    });
    await run.verify([{ operation: "search", outcome: 401, attempt: 1 }]);
    expect(response.status).toBe(400);
  } finally {
    await run.stop();
  }
});
```

运行 `npx playwright test search.spec.ts`。航司客户端应收到 HTTP 401，经典应用应返回 HTTP 400。对于会改变状态的操作，还需检查界面和数据库记录。

驱动为每次测试尝试注册一个会话。每个根请求都有新的链路 ID 和回放 ID。请让测试入口和受信任的内部服务保留以下 W3C 请求头。

| 请求头 | 用途 |
| --- | --- |
| `traceparent` | 携带链路 ID 和父跨度 ID。 |
| `tracestate` | `sp=mode:replay;tid:T;rid:R` 表示回放。T 与链路 ID 一致，R 标识本次执行。 |
| `baggage` | `sp.session.id=S` 将带回放标记的请求路由到已注册的会话。 |

仅携带会话标识的普通请求按原有逻辑处理。例如，一次未标记的搜索可以访问供应商，下一次带标记的搜索仍会收到首次注入的响应。本示例仅对入口服务发出的调用进行注入。

## 指定客户端收到的结果

操作目录根据入口 POST 路径、依赖服务和出站 POST 路径匹配目标。运行前先检查可用字段、客户端能力和样本。探针未就绪、匹配到多个操作或客户端不受支持时，注册会失败。

使用同步处理函数。通过 `ctx.operation`、`ctx.attempt`、`ctx.entry`、`ctx.call`、`ctx.traceId`、`ctx.replayId` 和 `ctx.sessionId` 读取调用信息。通过 `ctx.call.bodyState` 和 `ctx.call.present` 区分不可用字段和允许读取的值。第二次提交会增加调用次数。传输层重发消息时会复用原有决定。

| 返回值 | 作用 |
| --- | --- |
| `ctx.reply(504, { error: "Gateway timeout" })` | 返回 HTTP 响应 |
| `ctx.raw(200, "{bad", "application/json")` | 用格式错误的文本验证解析器 |
| `ctx.timeout("read")` | 触发客户端原生读取超时。使用 `outcome: "timeout"` 验证 |
| `ctx.fail("Unexpected ticket notice")` | 阻止不允许的调用并使验证失败 |

构造完整响应时无需录制。在 `start` 中传入 `samples: { decline: { code: "CARD_DECLINED" } }`，再返回 `ctx.reply(402, ctx.sample("decline"))`。如需使用已授权的脱敏样本，从操作目录获取样本标识，传入 `recordings: { decline: handle }`。驱动在启动时固定样本内容，每次读取都返回新的副本。

经典应用使用 Spring RestTemplate 和 WebClient 6.1.1、Apache HttpClient 3.1 和 4.5.14、Apache HttpAsyncClient 4.1.5、OkHttp 4.11.0、Feign 13.5、Ning 1.9.40 以及 JDK 21 URLConnection。实际支持范围以测试环境的探针报告为准。

## 在终端中控制会话

在 Unix 主机上的可信测试项目中运行 `sp inject serve`，并保持进程运行。并行运行多个进程时，为每个进程单独指定 `--socket` 路径。对应的客户端使用相同路径。套接字目录须归当前用户所有，权限为 `0700`。运行 `sp inject serve --handlers ./callbacks.mjs` 可加载具名工厂函数。每个工厂函数都返回一个新的同步处理函数。

在另一个终端中进入同一测试项目，使用相同的 `OTA_BASE_URL` 和 `jq` 运行上面的搜索示例。会话持续到主动停止或两分钟租期结束。

```sh
jq -n --arg baseURL "$OTA_BASE_URL" '{baseURL: $baseURL}' | sp inject inspect --json
id=$(jq -n --arg url "$OTA_BASE_URL" '{
  baseURL: $url,
  targets: {search: {entry: "/api/flights/search", service: "airline", path: "/airshopping"}},
  reply: {status: 401, body: {error: "Unauthorized"}}
}' | sp inject start --json | jq -er '.data.sessionId')
jq -n --arg id "$id" '{
  sessionId: $id, path: "/api/flights/search",
  json: {fromCity: "LHR", toCity: "CDG", tripType: "ONE_WAY",
    departureDate: (now + 86400 | strftime("%Y-%m-%d")), cabinClass: "ECONOMY",
    passengerInfo: {adults: 1, children: 0, infants: 0}}
}' | sp inject post --json
jq -n --arg id "$id" '{sessionId: $id}' | sp inject history --json
jq -n --arg id "$id" \
  '{sessionId: $id, expected: [{operation: "search", outcome: 401}]}' | sp inject verify --json
jq -n --arg id "$id" '{sessionId: $id}' | sp inject stop --json
```

应用应返回 HTTP 400，`search` 产生一条 401 回执，验证结果为 `COMPLETE`。如果验证失败，先保存脱敏后的调用记录，再停止会话。自动化脚本在清理时应保留原有失败退出码。使用工厂函数时，将 `reply` 字段替换为 `handler`，值为导出的工厂函数名。

## 复用同一个处理函数

- **MCP**。在同一主机上运行 `sp inject mcp`，通过标准输入输出提供服务。`inject_inspect`、`inject_start`、`inject_post`、`inject_history`、`inject_verify` 和 `inject_stop` 使用相同的 JSON 字段。
- **Web**。从 `@softprobe/injection/web` 导入 `inject`。把当前测试的 `browser` 传给 `start`。使用 `trace.window` 包裹操作，核对结果与回执中的 `traceId`。
- **原生应用**。使用 `@softprobe/injection/mobile` 和兼容的测试版应用。向 `start` 传入 `platform`、`serial` 和 `startupPath`。使用 `run.launchArguments` 启动应用。Android 的启动参数名为 `api_base_url`，iOS 的为 `-API_BASE_URL`。应用必须保留 API 基地址中的路径并在启动时发送 GET 请求。点击前等待 `run.ready()` 完成。
- **Maestro**。在 Node 中调用 `@softprobe/injection/maestro` 的 `runMaestro`，传入移动端选项、处理函数名 `name`、处理函数 `handle`、流程文件路径 `flow` 和预期回执 `expected`。将 `AREX_BASE_URL` 传给应用。处理函数名为 `decline` 时，点击前在 Maestro 脚本中检查 `http.get(AREX_DRIVER + "/ready/decline").ok`。只在本地 Node 进程中导入模块。

## 排查验证失败

将按顺序排列的预期结果传给 `verify`，只调用一次。驱动停止接收新请求，等待已发出的回放请求全部完成。回执包含会话 ID、链路 ID、回放 ID、调用 ID、调用次数和两份摘要，分别对应选定响应与实际交付的响应。断言失败时，在清理前保存 `run.history()`。

- `COMPLETE` 表示客户端收到了预期结果。应用断言仍可能失败。
- `FAIL` 表示结果不符、出现多余调用或触发了禁止的调用。检查是否重复提交，或在支付被拒后仍发送了通知。
- `INVALID` 表示证据不足。检查首次预期调用、应用源地址、探针状态、处理函数错误和回执。驱动断开或决定超时都会使测试无效。Java 探针等待决定的时限为三秒。阻塞处理函数不能模拟 HTTP 504 或原生读取超时。

经典旅行应用即使收到正确的响应，也可能出现应用错误。检查搜索结果为空时浏览器是否抛出异常，以及订单查询失败时页面是否显示错误。确认行李回执包含所购项目，并确认支付失败后未发送出票通知。排查问题时请保留这些断言。
