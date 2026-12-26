---
title: Simulate Java dependency responses with sp inject
---

# Simulate Java dependency responses with sp inject

Test how your application handles an airline error or a declined payment.
Your test selects the response in Node.js. The application still runs its
controller, maps the result and writes to its database. A receipt tells you
what the Java HTTP client received. Check the application result separately.

## Prepare an isolated test

[`@softprobe/injection`](https://github.com/softprobe/softprobe-js/tree/main/packages/injection)
is an open-source Node.js driver. Ask your test administrator for a matching
Arex relay, Java agent, and approved operation catalog. The terminal and MCP
examples also require the matching `sp` CLI.

Use an isolated test project and a synthetic database. Block public provider
traffic. Never point the driver at production or enable replay in this JVM.

- On the worker, supply the relay URL in `SP_API_URL` and the driver credential
  in `SP_TOKEN`. Set `OTA_BASE_URL` to the application origin without a path.
- On the test JVM, attach the supplied agent with
  `-javaagent:/opt/inject/sp-agent.jar -Dsp.inject=true`. Set `SP_APP_ID`,
  `SP_API_URL` and a separate `SP_INGESTION_KEY` through the deployment.
  Keep both credentials out of browser headers, app launch arguments and reports.

## Build and install the Playwright driver

Check out [softprobe-js](https://github.com/softprobe/softprobe-js) next to your
TypeScript test project. Build the driver and its matching `@softprobe/e2e`
and `@softprobe/tracing` packages together. Run these commands from your test
project with Node.js 24.15 or later.

```sh
artifacts="$PWD/vendor/softprobe"
mkdir -p "$artifacts"
(
  cd ../softprobe-js &&
  npm ci &&
  npm run build -w @softprobe/tracing -w @softprobe/e2e -w @softprobe/injection &&
  npm pack -w @softprobe/tracing -w @softprobe/e2e -w @softprobe/injection --pack-destination "$artifacts"
) &&
npm install -D "$artifacts"/*.tgz @playwright/test@1.66.1 @types/node@24 &&
npx playwright install --only-shell chromium
```

Include `search.spec.ts` in your project's `tsconfig.json`. Use static imports.
The worker loads TypeScript, packages, and JSON with its own privileges.
Only run trusted suites.

## Check a search failure in Playwright

This example uses a classic travel deployment with the airline search
operation. Save it as `search.spec.ts`. The test binds a browser context
before any request. Its API call uses the same session as a browser action.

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

Run `npx playwright test search.spec.ts`. The airline client receives HTTP
401. The classic application returns HTTP 400. Check the UI and stored rows
as well when a journey changes state.

The driver creates a session for each attempt. It admits a fresh W3C trace
before each matched request. A copied or stale trace cannot reuse another
test's admission. Trusted services can forward context and confirm completion.
This preview selects targets on the entry service only.

Use a dedicated JVM for injection. Configure the authenticated test ingress
to enforce the application origin. It must preserve `X-SP-Inject-Entry: 1`,
`traceparent` and the `sp.session.id` member of `baggage` together. Reject
test requests if any part is missing. The agent uses the configured origin
and cannot recover stripped headers.

Unmarked requests without session baggage follow the ordinary path. This
JVM rejects a session ID sent on its own, even for tracing. Send traffic
that uses session baggage only for tracing to a separate deployment.

## Choose what the client receives

The catalog matches the incoming POST path, dependency service and outgoing
POST path. Check its fields, capabilities and samples before a test. A missing
agent, ambiguous operation or unsupported client prevents registration.

Use a synchronous handler. It can read `ctx.operation`, `ctx.attempt`,
`ctx.entry`, `ctx.call`, `ctx.traceId` and `ctx.sessionId`. Use
`ctx.call.bodyState` and `ctx.call.present` to distinguish an unavailable
field from an approved value. A second submission advances the attempt.
A repeated transport message reuses the same decision.

| Return value | Effect |
| --- | --- |
| `ctx.reply(504, { error: "Gateway timeout" })` | Deliver an HTTP response |
| `ctx.raw(200, "{bad", "application/json")` | Exercise a parser with malformed text |
| `ctx.timeout("read")` | Raise the client's native read timeout. Verify with `outcome: "timeout"` |
| `ctx.fail("Unexpected ticket notice")` | Block a forbidden call and fail verification |

For a full synthetic reply, you need no recording. Pass
`samples: { decline: { code: "CARD_DECLINED" } }` to `start` and return
`ctx.reply(402, ctx.sample("decline"))`. To use an approved sanitized sample,
pass `recordings: { decline: handle }` with a handle from the operation.
The driver pins a copy at startup. Each read returns a fresh copy.

The classic versions are Spring RestTemplate and WebClient 6.1.1,
Apache HttpClient 3.1 and 4.5.14, Apache HttpAsyncClient 4.1.5,
OkHttp 4.11.0, Feign 13.5, Ning 1.9.40 and JDK 21 URLConnection.
Check the agent's reported capabilities for your build.

## Control a session from a terminal

Run `sp inject serve` in the trusted project on a Unix host. Leave the
process running. For a parallel host, use the same separate `--socket`
path on the host and its clients. Its directory must belong to you and have
mode `0700`. Use `sp inject serve --handlers ./callbacks.mjs` to load named
factories. Each factory returns a new synchronous handler.

In another terminal, use `jq` and a synthetic pending payment in
`payment.json` that your application accepts. Run the commands in one shell.
The host owns the callback until you stop the session or its two-minute lease
expires.

```sh
jq -n --arg baseURL "$OTA_BASE_URL" '{baseURL: $baseURL}' | sp inject inspect --json
id=$(jq -n --arg url "$OTA_BASE_URL" '{
  baseURL: $url,
  targets: {authorize: {entry: "/api/flights/payandissue", service: "payment",
    path: "/v1/payments/authorize"}},
  reply: {status: 402, body: {code: "CARD_DECLINED"}}
}' | sp inject start --json | jq -er '.data.sessionId')
jq -n --arg id "$id" --slurpfile pay payment.json \
  '{sessionId: $id, path: "/api/flights/payandissue", json: $pay[0]}' | sp inject post --json
jq -n --arg id "$id" '{sessionId: $id}' | sp inject history --json
jq -n --arg id "$id" \
  '{sessionId: $id, expected: [{operation: "authorize", outcome: 402}]}' | sp inject verify --json
jq -n --arg id "$id" '{sessionId: $id}' | sp inject stop --json
```

Expect a single 402 receipt and a `COMPLETE` verdict. If verification fails,
save the sanitized history and stop the session. In automation, preserve
the failing exit code during cleanup. To use a factory, replace `reply` with
`handler` and the exported factory name.

## Reuse the same handler

- **MCP**. Start `sp inject mcp` as a stdio server alongside the same host.
  Use `inject_inspect`, `inject_start`, `inject_post`, `inject_history`,
  `inject_verify` and `inject_stop` with the same JSON fields.
- **Web**. Import `inject` from `@softprobe/injection/web`. Pass the active
  `browser` fixture to `start`. Compare the receipt's `traceId` with the
  result of `trace.window` around the action.
- **Native**. Use `@softprobe/injection/mobile` with a compatible build. Pass
  `platform`, `serial` and `startupPath` to `start`. Launch the app with
  `run.launchArguments`. The build must preserve the path in the supplied
  API base URL and send a startup GET. The launch key is `api_base_url` on
  Android and `-API_BASE_URL` on iOS. Await `run.ready()` before a tap.
- **Maestro**. In Node, call `runMaestro` from `@softprobe/injection/maestro`
  with the mobile options, `name`, `handle`, `flow` and `expected` receipts.
  Pass `AREX_BASE_URL` to the app. For a handler named `decline`, check
  `http.get(AREX_DRIVER + "/ready/decline").ok` in a Maestro script before
  the tap. Keep Node imports in the companion.

## Read a failed check

Call `verify` once with the ordered list of expected deliveries. It seals the
session and waits for admitted work to finish. A receipt includes the call
ID, trace ID, attempt and separate digests of the selected and delivered
responses. Save `run.history()` before cleanup if an assertion fails.

- `COMPLETE` confirms the expected native deliveries. An application
  assertion can still fail.
- `FAIL` reports a wrong result, an extra delivery or a forbidden call.
  Check for another submission or a notification after a decline.
- `INVALID` means the run lacks trustworthy evidence. Check the first
  expected call, app origin, agent readiness, callback errors and receipts.
  A lost driver or an expired decision invalidates the test. The Java
  decision deadline is three seconds. A stalled callback cannot simulate
  an HTTP 504 or a native read timeout.

The classic travel demo can expose application errors even with a valid
receipt. Check empty search results for a browser exception and failed
lookups for a visible error. Verify that baggage receipts list the items
and that a failed payment never sends a ticket confirmation. Keep these
assertions active when you investigate a failure.
