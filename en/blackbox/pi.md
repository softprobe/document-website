---
title: Pi
---

# Trace Pi sessions

Use the Softprobe Pi extension to send coding-agent sessions to Blackbox. The extension captures prompts, assistant messages, and tool inputs and outputs. Only enable it where you are allowed to send that content to your Blackbox workspace. Secrets in free text are not reliably redacted.

## Before you begin

- Install Pi 1.8.0 and configure a model.
- Create an Ingestion Key in Explorer under **Agents → + Connect agent**.
- Have Node.js 22.19 or later available.

## Install and configure

After the package is published, install it with:

```sh
pi install npm:@softprobe/pi
```

Configure the shell that starts Pi. Replace the placeholder with your Ingestion Key.

```sh
export INGESTION_KEY="<Ingestion Key>"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/json"
```

The default destination is the production Explorer endpoint. For staging or self-hosting, set `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` to the full traces endpoint for that deployment.

## Try a session

Start Pi and ask it to run a tool, for example:

```text
Use the shell to print hello world, then tell me what it printed.
```

Wait for the reply and open **Sessions** in Explorer. Open the new session associated with your Ingestion Key and inspect the agent turn, model response, and tool input and output. If it does not appear, check the time range, the key, and the traces endpoint. Restart Pi after changing configuration.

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

## Capture and removal

The extension records Pi's conversation and assistant messages and tool arguments and results. Its provider request event depends on Pi's provider and transport and can contain an incremental request. It does not guarantee raw HTTP request or response bytes. The tracing SDK redacts configured sensitive structured keys, but it cannot reliably remove secrets embedded in text. Export failures do not stop Pi. A process that exits abruptly may lose buffered spans.

Run `pi remove npm:@softprobe/pi` to remove the extension and restart Pi. To stop export in an embedded host, remove the extension from its resource loader.
