---
title: Pi
---

# Trace Pi sessions

Use `@softprobe/pi` to send Pi coding-agent sessions or embedded Pi agent-core runs to Blackbox. The integration captures prompts, assistant messages, and tool inputs and outputs. Only enable it where you are allowed to send that content to your Blackbox workspace. Secrets in free text are not reliably redacted.

## Before you begin

- For the coding-agent extension, install Pi 1.8.0 and configure a model. For a direct agent-core application, use version 0.80.10.
- Create an Ingestion Key in Explorer under **Agents → + Connect agent**.
- Have Node.js 22.19 or later available.

## Select the trace endpoint {#select-the-trace-endpoint}

Set the full traces endpoint in the shell that starts Pi or your application. Use an Ingestion Key from the same workspace. For a custom self-hosted deployment, use [its own OTLP endpoint](/en/blackbox/configuration#managed-cloud-endpoints).

::: code-group

```sh [Staging]
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://blackbox-ingest-staging.softprobe.ai/v1/traces"
```

```sh [Production after cutover]
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://blackbox-ingest.softprobe.ai/v1/traces"
```

```sh [Local defaults]
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:4318/v1/traces"
```

:::

## Install and configure the coding-agent extension

Install the published `@softprobe/pi` extension. The install was verified with version 0.2.12.

```sh
pi install npm:@softprobe/pi
```

Configure the shell that starts Pi. Replace the placeholder with your Ingestion Key.

```sh
export INGESTION_KEY="<Ingestion Key>"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/json"
```

## Try a session

Start Pi and ask it to run a tool, for example:

```text
Use the shell to print hello world, then tell me what it printed.
```

Wait for the reply and open **Sessions** in Explorer. Open the new session associated with your Ingestion Key and inspect the agent turn, model response, and tool input and output. If it does not appear, check the time range, the key, and the traces endpoint. Restart Pi after changing configuration.

## Trace Pi agent core without changing code

For an unbundled Node.js application using Pi agent core 0.80.10, install `@softprobe/pi` and `@opentelemetry/auto-instrumentations-node` in the application environment. Node.js 22.19 or later is required. Make both packages available in the runtime environment. For example, install them without changing `package.json`:

```sh
npm install --no-save @softprobe/pi @opentelemetry/auto-instrumentations-node
```

In the same shell where you selected the trace endpoint, run the following commands from the application directory so Node.js can resolve both packages. Replace the placeholder with an Explorer Ingestion Key. Encode spaces in OTLP header values as `%20`.

```sh
export INGESTION_KEY="<Ingestion Key>"
export OTEL_SERVICE_NAME="my-agent"
export OTEL_RESOURCE_ATTRIBUTES="agent.name=my-agent"
export OTEL_TRACES_EXPORTER=otlp
export OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer%20${INGESTION_KEY}"
export NODE_OPTIONS="--import @opentelemetry/auto-instrumentations-node/register --import @softprobe/pi/register"
node app.js
```

If the application already starts the OpenTelemetry SDK, keep that setup and add `--import @softprobe/pi/register` before the application starts. The existing SDK owns export and shutdown. Do not register a second OpenTelemetry SDK.

For `AgentHarness`, the adapter groups turns using the ID in Pi's `Session` metadata. Pi generates session IDs by default. Application-supplied IDs must be unique within the Blackbox workspace.

For a lower-level `Agent`, the adapter automatically groups turns using `agent.sessionId`. Pi passes this optional ID to the model provider and does not guarantee that it identifies a chat. To group chats correctly, the application must use the same nonempty ID for every turn in a chat and a different ID for each chat within the Blackbox workspace. Reusing an ID for separate chats combines their traces. If the ID is missing or invalid, the adapter skips tracing and reports the invalid ID.

The preload does not trace bundled copies of Pi or direct calls to the low-level `agentLoop` functions.

Open **Sessions** in Explorer and search for the Pi session ID. Check the prompts, model responses, and tool calls for the chat. The same capture and redaction limitations described below apply.

## Trace a Pi agent core application

If your application uses `@earendil-works/pi-agent-core` directly, use the core adapter from the same `@softprobe/pi` package. This adapter supports agent core 0.80.10. It does not require `pi-coding-agent`. The coding-agent extension supports version 1.8.x; using coding-agent 0.80.10 alongside this package can cause an npm peer dependency conflict.

```sh
npm install @softprobe/pi @softprobe/tracing @earendil-works/pi-agent-core@0.80.10
```

Configure the OTLP environment variables above before starting your application. Attach the adapter before the first prompt, and use the same stable ID for all runs in a conversation:

```ts
import { Agent } from "@earendil-works/pi-agent-core";
import { SoftprobeClient } from "@softprobe/tracing";
import { attachPiAgent } from "@softprobe/pi/core";

// Configure the model and tools for your application.
const agent = new Agent({ /* your existing agent options */ });
const client = SoftprobeClient.fromEnv({ serviceName: "my-agent" });
const tracing = attachPiAgent(agent, { client, sessionId: "conversation-123" });

try {
  await agent.prompt("Hello");
} finally {
  await agent.waitForIdle();
  tracing.detach();
  await client.shutdown();
}
```

A run records the user input, model context and response, token usage, and tool arguments and results. Generation duration ends when the model response completes; tool execution is measured separately. Cost values depend on the model rates configured in Pi. The captured model context is the context passed to Pi's stream function; provider HTTP payloads can differ. The application owns the client, so shut it down only after every agent using it has finished. Attach and detach while the agent is idle. If you replace `agent.streamFn`, detach first and attach again after the replacement.

### Link Pi tools to REST spans

This release-candidate feature uses `withPiToolContext` from the candidate SDK build. The published installation shown above remains the setup for capturing Pi sessions. The helper was verified with Pi agent core 0.80.10 in both the explicit adapter and the OpenTelemetry preload. [Build the verified SDK candidate](https://github.com/softprobe/softprobe-js/blob/c5534da406667d48c7fa84846ba8d4b6d9911b0f/README.md#develop)

In your Pi `Agent` tool's `execute(toolCallId, input)` callback, use the call ID supplied by Pi to run the downstream request. In this demo-ota v3.0.0 example, `travelApiUrl` is the base URL of the traditional REST backend, and `input` is the flight search request.

```ts
import { withPiToolContext } from "@softprobe/pi/core";

async function searchFlights(toolCallId: string, input: object) {
  return withPiToolContext(agent, toolCallId, injectHeaders =>
    fetch(new URL("/api/flights/search", travelApiUrl), {
      method: "POST",
      headers: injectHeaders({ "content-type": "application/json" }),
      body: JSON.stringify(input),
    }),
  );
}
```

Use `injectHeaders` for an uninstrumented HTTP client. When the OpenTelemetry preload instruments `fetch`, pass the content-type header directly and keep the request inside the callback. The HTTP instrumentation then propagates the tool context without a second set of headers.

After the trip, look up the Pi session in Explorer. Each search, booking, payment, and order lookup should show a REST span linked to its tool in the same session. Check the tool and HTTP bodies and the separate ticket issuance notification for the paid booking. The demo uses the Java Collector setup to retain the session ID and HTTP payloads. [Java Collector setup](https://github.com/softprobe/blackbox/tree/fb389e7a2e2a76abb5a8f192933c33b695dc639a/examples/ingestion/java-http2) · [Demo-ota walkthrough](/en/blackbox/end-to-end-session-tracing)

## Embedded Pi

Install `@softprobe/pi` and `@earendil-works/pi-coding-agent` in your application. Add the extension to the resource loader and bind it before prompting:

```ts
import { createAgentSession, DefaultResourceLoader, getAgentDir } from "@earendil-works/pi-coding-agent";
import softprobePi from "@softprobe/pi";

const resourceLoader = new DefaultResourceLoader({
  cwd: process.cwd(),
  agentDir: getAgentDir(),
  extensionFactories: [softprobePi],
});
await resourceLoader.reload();
const { session } = await createAgentSession({ resourceLoader });

try {
  await session.bindExtensions({});
  await session.prompt("Use the shell to print hello world.");
} finally {
  await session.extensionRunner.emit({ type: "session_shutdown", reason: "quit" });
  session.dispose();
}
```

Configure the OTLP environment variables before starting the application. The shutdown event flushes the extension before `dispose()`. An embedded host that already manages extension shutdown must not emit it twice. See [Pi SDK extensions](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/sdk.md#extensions).

### Link coding-agent tools to REST spans

Build the [Pi extension candidate](https://github.com/softprobe/softprobe-js/tree/97e174abb96d41568a1ddb73be336ef4cccb07cc/packages/pi). For a CLI session, install the local package with `pi install /path/to/softprobe-js/packages/pi`. For embedded Pi, load that same build through the resource loader above. Both paths were verified on Pi coding-agent 1.8.0 with OTLP HTTP/JSON.

Use the session manager and call ID Pi passes to the tool's `execute` handler.

```ts
import { withPiExtensionToolContext } from "@softprobe/pi";

async function execute(toolCallId, input, signal, _onUpdate, ctx) {
  const response = await withPiExtensionToolContext(ctx.sessionManager, toolCallId, injectHeaders =>
    fetch(new URL("/api/flights/search", travelApiUrl), {
      method: "POST",
      headers: injectHeaders({ "content-type": "application/json" }),
      body: JSON.stringify(input),
      signal,
    }),
  );
  return { content: [{ type: "text", text: await response.text() }], details: {} };
}
```

Verify the four demo-ota operation spans and ticket issuance in the stored Pi session. [Installed and embedded trip evidence](https://github.com/softprobe/dev/issues/517#issuecomment-7658071102)

## Capture and removal

The extension records Pi's conversation and assistant messages and tool arguments and results. Its provider request event depends on Pi's provider and transport and can contain an incremental request. It does not guarantee raw HTTP request or response bytes. The tracing SDK redacts configured sensitive structured keys, but it cannot reliably remove secrets embedded in text. Export failures do not stop Pi. A process that exits abruptly may lose buffered spans.

Run `pi remove npm:@softprobe/pi` to remove the extension and restart Pi. In an embedded host, load the extension once. If your resource loader registers the factory, remove the npm extension from the embedded host’s package list to avoid duplicate spans.
