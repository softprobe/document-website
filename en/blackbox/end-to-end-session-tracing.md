---
title: End-to-end session tracing with payloads
---

# End-to-end session tracing with payloads

Search, book, pay, and issue a ticket in the Travel OTA demo. Follow the journey in one session in [Softprobe Explorer](https://blackbox.softprobe.ai/explorer), from the browser to the REST backend and, in AI flavors, through the model and tool calls.

This walkthrough uses [Travel OTA v3.0.0](https://github.com/softprobe/demo-ota/releases/tag/v3.0.0). Its pre-instrumented images add browser recording, agent telemetry where applicable, and OpenTelemetry eBPF Instrumentation (OBI) to the plain app images.

## Architecture and instrumentation seams

Inside the container, Nginx listens on port `8080`, serves the chat web app (`travel-web`) at `/agent`, and proxies `/agent/api/*` to the AI agent server (`travel-agent` on `127.0.0.1:4311`), which calls the Spring Boot service (`travel-ota` on `127.0.0.1:8081`), PostgreSQL (`127.0.0.1:5432`), payment and notification sandboxes (`127.0.0.1:8082` and `127.0.0.1:8083`), and the external airline NDC API:

<div class="sp-arch-diagram" role="img" aria-label="Travel OTA single-container demo architecture with three traced tiers: Web App in Browser JS, AI Agent Server in Node.js or Python, and Java Backend in Spring Boot with PostgreSQL.">
  <div class="sp-arch-flow">
    <div class="sp-arch-card">
      <div class="sp-arch-card-head">
        <span class="sp-arch-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
            <rect x="3" y="4" width="18" height="16" rx="2.5" />
            <line x1="3" y1="9" x2="21" y2="9" />
            <circle cx="6.5" cy="6.5" r="0.8" fill="currentColor" stroke="none" />
            <circle cx="9.5" cy="6.5" r="0.8" fill="currentColor" stroke="none" />
          </svg>
        </span>
        <span class="sp-arch-port">:8080/agent</span>
      </div>
      <div class="sp-arch-title">1. Web App</div>
      <div class="sp-arch-runtime">Browser JS</div>
      <div class="sp-arch-desc">Chat UI in the user's browser</div>
      <div class="sp-arch-badges" aria-label="Instrumentation">
        <span class="sp-inst-badge sp-inst-sdk">
          <svg viewBox="0 0 16 16" fill="none" aria-hidden="true">
            <circle cx="8" cy="8" r="3" fill="currentColor" />
            <circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="1.5" stroke-dasharray="2.5 2" />
          </svg>
          @softprobe/web-record
        </span>
      </div>
    </div>
    <div class="sp-arch-arrow" aria-hidden="true">
      <span class="sp-arch-arrow-label">HTTP</span>
      <svg viewBox="0 0 48 16" fill="none">
        <line x1="2" y1="8" x2="40" y2="8" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" />
        <path d="M35 3.5L41 8L35 12.5" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" />
      </svg>
    </div>
    <div class="sp-arch-card">
      <div class="sp-arch-card-head">
        <span class="sp-arch-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
            <path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3z" />
            <path d="M12 12l8-4.5" />
            <path d="M12 12v9" />
            <path d="M12 12L4 7.5" />
          </svg>
        </span>
        <span class="sp-arch-port">:4311</span>
      </div>
      <div class="sp-arch-title">2. AI Agent Server</div>
      <div class="sp-arch-runtime">Node.js or Python</div>
      <div class="sp-arch-desc">Runs Vercel AI, LangGraph, or Google ADK tool calls</div>
      <div class="sp-arch-badges" aria-label="Instrumentation">
        <span class="sp-inst-badge sp-inst-sdk">
          <svg viewBox="0 0 16 16" fill="none" aria-hidden="true">
            <circle cx="8" cy="8" r="3" fill="currentColor" />
            <circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="1.5" stroke-dasharray="2.5 2" />
          </svg>
          softprobe-js / softprobe-py
        </span>
      </div>
    </div>
    <div class="sp-arch-arrow" aria-hidden="true">
      <span class="sp-arch-arrow-label">HTTP</span>
      <svg viewBox="0 0 48 16" fill="none">
        <line x1="2" y1="8" x2="40" y2="8" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" />
        <path d="M35 3.5L41 8L35 12.5" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" />
      </svg>
    </div>
    <div class="sp-arch-card">
      <div class="sp-arch-card-head">
        <span class="sp-arch-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
            <rect x="3" y="4" width="18" height="6" rx="2" />
            <rect x="3" y="14" width="18" height="6" rx="2" />
            <circle cx="7" cy="7" r="1" fill="currentColor" stroke="none" />
            <circle cx="7" cy="17" r="1" fill="currentColor" stroke="none" />
          </svg>
        </span>
        <span class="sp-arch-port">:8081</span>
      </div>
      <div class="sp-arch-title">3. Java Backend</div>
      <div class="sp-arch-runtime">Spring Boot + PostgreSQL</div>
      <div class="sp-arch-desc">Handles flight search, booking, order lookup, payment, and issuance</div>
      <div class="sp-arch-badges" aria-label="Instrumentation">
        <span class="sp-inst-badge sp-inst-ebpf">
          <svg viewBox="0 0 16 16" fill="none" aria-hidden="true">
            <path d="M9 1.5L3.5 9H8L7 14.5L12.5 7H8L9 1.5Z" fill="currentColor" />
          </svg>
          OBI (eBPF)
        </span>
      </div>
    </div>
  </div>
  <div class="sp-arch-legend">
    <span class="sp-arch-legend-item">
      <span class="sp-inst-dot sp-inst-dot-sdk"></span>
      <strong>SDK Instrumentation</strong>: JS and Python packages for DOM replay, semantic UI actions, browser HTTP, and AI agent turns
    </span>
    <span class="sp-arch-legend-item">
      <span class="sp-inst-dot sp-inst-dot-ebpf"></span>
      <strong>OBI (eBPF)</strong>: Zero-code Linux kernel capture for Java HTTP bodies and PostgreSQL queries, with OpenTelemetry Java agent fallback when eBPF is unavailable
    </span>
  </div>
</div>

In AI flavors, the agent service owns `/agent/api/*`, conversation state, booking reviews and approvals, model calls, and tool orchestration. The REST backend serves the same business APIs for the agent and the classic browser. Start with the published Java backend. Any language replacement uses the same REST contract and leaves the agent API in the agent service. [Travel OTA v3.0.0 wire contracts](https://github.com/softprobe/demo-ota/blob/v3.0.0/contracts/agent-protocol.md)

The tiers share an ingestion key and correlate spans through `session.id`, `gen_ai.conversation.id` where applicable, and W3C trace context. Each tier has its own OpenTelemetry `service.name`: `travel-ota-web` for the classic browser, `travel-web` for the chat browser, `travel-agent` for the agent service, and `travel-ota` for the REST backend.

## Choose a published container flavor

Use the published `v3.0.0-rc.1` tags with `docker.io/softprobe/demo-ota`. The pre-instrumented tags include the capture fixes below. With the plain tags, configure instrumentation outside the application. [Published container tags](https://hub.docker.com/r/softprobe/demo-ota/tags?name=v3.0.0-rc.1)

| Flavor | Pre-instrumented tag | Plain app tag |
| --- | --- | --- |
| Classic web | `v3.0.0-rc.1-classic-blackbox` | `v3.0.0-rc.1-classic` |
| Vercel AI | `v3.0.0-rc.1-vercel-ai-blackbox` | `v3.0.0-rc.1-vercel-ai` |
| LangGraph | `v3.0.0-rc.1-langgraph-py-blackbox` | `v3.0.0-rc.1-langgraph-py` |
| Google ADK | `v3.0.0-rc.1-google-adk-py-blackbox` | `v3.0.0-rc.1-google-adk-py` |

## Run the demo in one Docker command

In [Explorer](https://blackbox.softprobe.ai/explorer), open **Settings → Ingestion Keys** and copy your workspace ingestion key. Use synthetic traveler and payment information from the demo. The classic flavor has no model prerequisite.

### Start the classic browser

```sh
export INGESTION_KEY="spk_REPLACE_WITH_INGESTION_KEY"

docker run --rm --privileged -p 127.0.0.1:8080:8080 \
  -e INGESTION_KEY \
  docker.io/softprobe/demo-ota:v3.0.0-rc.1-classic-blackbox
```

### Start an AI flavor

Supply a Gemini API key to the agent flavor. Use one flavor at a time on port `8080`.

```sh
export INGESTION_KEY="spk_REPLACE_WITH_INGESTION_KEY"
export GOOGLE_GENERATIVE_AI_API_KEY="YOUR_GEMINI_API_KEY"

docker run --rm --privileged -p 127.0.0.1:8080:8080 \
  -e INGESTION_KEY \
  -e GOOGLE_GENERATIVE_AI_API_KEY \
  docker.io/softprobe/demo-ota:v3.0.0-rc.1-vercel-ai-blackbox
```

Use `v3.0.0-rc.1-langgraph-py-blackbox` or `v3.0.0-rc.1-google-adk-py-blackbox` to run the same trip with a Python agent.

For [self-hosted Explorer](/en/blackbox/self-hosting) on the same Linux host, replace the port mapping with `--network host` and pass `-e OTEL_EXPORTER_OTLP_TRACES_ENDPOINT=http://127.0.0.1:8787/v1/traces` using your Explorer port. Both the browser and the container need to reach this endpoint. When Linux eBPF or tracefs is unavailable, the bundled OpenTelemetry Java agent captures Java HTTP spans and status codes. Use the Linux OBI launch above for the allowed request and response bodies in this walkthrough.

### Send the demo to local Blackbox {#send-the-demo-to-local-blackbox}

On Linux, [start the native Blackbox archive](/en/blackbox/getting-started#run-on-your-machine). In the local Explorer, open **Settings → Ingestion Keys** and copy the local workspace key. Then run the same pre-instrumented classic image with host networking so the backend and the browser reach the local OTLP/HTTP listener.

```sh
export INGESTION_KEY="spk_REPLACE_WITH_LOCAL_WORKSPACE_KEY"

docker run --rm --privileged --network host \
  -e INGESTION_KEY \
  -e OTEL_EXPORTER_OTLP_TRACES_ENDPOINT=http://127.0.0.1:4318/v1/traces \
  docker.io/softprobe/demo-ota:v3.0.0-rc.1-classic-blackbox
```

If you changed the OTLP/HTTP port, use the `OTLP HTTP` URL printed by `blackbox up`. Complete the journey below and open it in [local Explorer](http://127.0.0.1:8090). Copy its session ID into the [read-only DuckDB query](/en/blackbox/query/duckdb#open-the-catalog) to read the same capture from the original local warehouse. You can use the same catalog and session ID in [Polars](/en/blackbox/query/polars).

### Build the capture fixes for v3.0.0 {#build-the-capture-fixes-for-v3-0-0}

The published v3.0.0 Blackbox images predate fixes for full-session capture. The classic image misses browser order-lookup bodies and uses the secrets-only input policy. Vercel AI misses agent approval and payment spans, and LangGraph can capture both requests twice. Google ADK 2.16.1 fails to start with the OpenTelemetry versions bundled in its published Blackbox image. The published `v3.0.0-rc.1` tags include these fixes. To apply the same capture setup to the original plain `v3.0.0` image, build the overlay from this source revision.

```sh
git clone https://github.com/softprobe/demo-ota.git
cd demo-ota
git checkout --detach 17cd8fecf4a05b10fb4fba24709707e2b21589b8
flavor=google-adk-py
docker build --build-arg "BASE_IMAGE=docker.io/softprobe/demo-ota:v3.0.0-${flavor}" \
  -f "docker/Dockerfile.${flavor}-blackbox" -t "demo-ota-capture:${flavor}" .
```

Set `flavor` to one of the four names in the image table, such as `classic` or `vercel-ai`. Replace the image in the corresponding Docker launch command above with `demo-ota-capture:${flavor}`, then run the journey below. [Agent capture fixes](https://github.com/softprobe/demo-ota/pull/26) · [Classic capture fixes](https://github.com/softprobe/demo-ota/pull/27)

### Run a journey and inspect the Session Graph

1. Open [the classic site](http://127.0.0.1:8080/) or [the AI agent](http://127.0.0.1:8080/agent). Search for a one-way economy flight from LHR to CDG on a future date.
2. Choose an offer, enter `Alex Demo` as the traveler, and confirm the reservation. Record the booking reference.
3. Pay with the demo's sandbox details and complete issuance. Confirm that the payment and issuance evidence refers to the same booking.
4. In Explorer, open **Sessions** and select the session for this trip. Use **Graph** and **Span Detail** to follow the search, booking and pay-and-issue calls. Use **Replay** when recording is available.

Inspect the evidence available for your flavor:

| Tier | Evidence to inspect |
| --- | --- |
| Browser | The recording and the requests for flight search, booking and payment, with the approved JSON fields and redactions. The classic recording also emits semantic UI actions. |
| Agent | The conversation, model messages, tool arguments and results. Inspect reasoning spans when the provider exposes them. The traveler confirms the booking and payment through the agent workflow. |
| REST backend | `POST /api/flights/search`, `POST /api/flights/book`, `POST /api/flights/orders/query` when used, and `POST /api/flights/payandissue`. With outbound payload capture, inspect the linked payment authorization and the `TICKET_ISSUED` confirmation for the same booking. |

Follow the parent and child spans across services. If a stage is absent, inspect the service name, trace context and payload capture settings for that route and protocol. Keep the booking and payment evidence when narrowing the view to reduce health checks, static assets, or background polling.

Copy the session ID and the UTC time window to [query this same run](/en/blackbox/query/). Press `Ctrl+C` to stop the demo.

## How each tier is instrumented

The [`docker/blackbox/`](https://github.com/softprobe/demo-ota/tree/17cd8fecf4a05b10fb4fba24709707e2b21589b8/docker/blackbox) directory in `softprobe/demo-ota` wires all three tiers onto the plain flavor images without modifying any file under `apps/`, `agents/`, or `services/`:

### Browser (`@softprobe/web-record`)

[`docker/blackbox/10-blackbox.sh`](https://github.com/softprobe/demo-ota/blob/17cd8fecf4a05b10fb4fba24709707e2b21589b8/docker/blackbox/10-blackbox.sh) generates `/__softprobe/ota-init.js` and `/__softprobe/chat-init.js` at container startup and injects `<script src="/__softprobe/web-record.js"></script><script src="/__softprobe/chat-init.js"></script>` into HTML responses through Nginx `sub_filter`:

- Sets `serviceName` to `travel-web` in chat and `travel-ota-web` on the classic site. Both initializers use `inputCapture: "secrets-only"` and export traces and recordings. The classic initializer enables semantic UI actions.
- Configures [`httpBodyCapture.routes`](/en/blackbox/reference/web-record#httpbodycaptureoptions-and-httpbodycaptureroute) with wildcard `*` segments to trace business `POST` calls while skipping background `GET` polling.
- Captures JSON bodies up to 64 KiB and replaces `cardNumber`, `cvv`, `cvc`, `password`, and `secret` with `[REDACTED]`.
- Uses the travel conversation ID supplied by the chat app to group browser events and agent turns.

See [`@softprobe/web-record`](/en/blackbox/reference/web-record) and [`WebRecordInitOptions`](/en/blackbox/reference/web-record#webrecordinitoptions) for every option.

### AI agent server (`@softprobe/vercel-ai-sdk` and `softprobe-py`)

In `vercel-ai-blackbox`, [`docker/blackbox/init-vercel-ai.mjs`](https://github.com/softprobe/demo-ota/blob/17cd8fecf4a05b10fb4fba24709707e2b21589b8/docker/blackbox/init-vercel-ai.mjs) runs via `NODE_OPTIONS="--import /opt/softprobe/node/init-vercel-ai.mjs"` before `agents/vercel-ai/server.mjs` starts:

```js
import { context } from "@opentelemetry/api";
import { AsyncLocalStorageContextManager } from "@opentelemetry/context-async-hooks";
import { initVercelAiTelemetry } from "@softprobe/vercel-ai-sdk";

context.setGlobalContextManager(new AsyncLocalStorageContextManager().enable());

initVercelAiTelemetry({
	serviceName: process.env.SOFTPROBE_AI_SERVICE_NAME || "travel-agent",
	useSimpleProcessor: true,
});
```

In `langgraph-py-blackbox` and `google-adk-py-blackbox`, [`docker/blackbox/sitecustomize.py`](https://github.com/softprobe/demo-ota/blob/17cd8fecf4a05b10fb4fba24709707e2b21589b8/docker/blackbox/sitecustomize.py) loads via `PYTHONPATH=/opt/softprobe/python`, configures the agent runtime tracer and its instrumented integrations, and propagates W3C `traceparent` and `baggage` (`session.id` and `sp.session.id`) headers to `travel-ota`.

### Java backend (OpenTelemetry OBI)

[`docker/Dockerfile.classic-blackbox`](https://github.com/softprobe/demo-ota/blob/17cd8fecf4a05b10fb4fba24709707e2b21589b8/docker/Dockerfile.classic-blackbox) and the AI `-blackbox` Dockerfiles install official OpenTelemetry OBI `v1.0.0` inside the container. [`docker/blackbox/20-obi-post-start.sh`](https://github.com/softprobe/demo-ota/blob/17cd8fecf4a05b10fb4fba24709707e2b21589b8/docker/blackbox/20-obi-post-start.sh) renders [`docker/blackbox/obi.yaml.template`](https://github.com/softprobe/demo-ota/blob/17cd8fecf4a05b10fb4fba24709707e2b21589b8/docker/blackbox/obi.yaml.template), selects the `app.jar` Java process (`OTEL_SERVICE_NAME=travel-ota`), propagates W3C `headers`, enables PostgreSQL query capture, redacts `cardNumber` and `cvv` on payment routes, and extracts JSON bodies for `/api/flights/*`, `/v1/payments/*`, `/v1/notifications/*`, and `/ndc/v21.3/*`.

To use OBI with another service, follow the [Blackbox OBI instrumentation guide](/en/blackbox/instrumentation/obi).

## Use your own app

To apply this pattern to your own stack, assign a distinct OpenTelemetry `service.name` to each tier:

1. **Web app.** For bundled apps (Vite, Next.js, Webpack), install [`@softprobe/web-record`](/en/blackbox/reference/web-record) and call [`RecordSdk.init`](/en/blackbox/reference/web-record#recordsdk-init-options) with `ingestionKey` and `serviceName`. For plain HTML pages without a bundler, load `web-record.js` before your app script, call `window.RecordSdk.init(...)`, and allow your OTLP endpoint origin in `connect-src`. Use [`httpBodyCapture`](/en/blackbox/reference/web-record#httpbodycaptureoptions-and-httpbodycaptureroute) to scope routes or add `redactJsonPaths`.
2. **AI agent server.** Install [`@softprobe/vercel-ai-sdk`](/en/blackbox/vercel-ai-sdk#api-reference) and [`@softprobe/tracing`](/en/blackbox/reference/tracing), then call [`initVercelAiTelemetry`](/en/blackbox/vercel-ai-sdk#initvercelaitelemetry-options) at server startup. For Python, OpenAI, LangChain, LangGraph, Google ADK, OpenCode, or standard OpenTelemetry GenAI (`gen_ai.*`), see the [Python SDK (`softprobe-py`)](/en/blackbox/reference/softprobe-py) and [JavaScript and TypeScript SDK (`softprobe-js`)](/en/blackbox/reference/softprobe-js) references.
3. **Backend services.** Use [OBI](/en/blackbox/instrumentation/obi) to capture a running Linux service, or follow the [OpenTelemetry guide for your language](/en/blackbox/instrumentation/#language-guides) to add session IDs and optional HTTP bodies.

## API references

- [JavaScript and TypeScript SDK (`softprobe-js`)](/en/blackbox/reference/softprobe-js) for [`@softprobe/web-record`](/en/blackbox/reference/web-record), [`@softprobe/vercel-ai-sdk`](/en/blackbox/vercel-ai-sdk#api-reference), and [`@softprobe/tracing`](/en/blackbox/reference/tracing)
- [Python SDK (`softprobe-py`)](/en/blackbox/reference/softprobe-py) for `SoftprobeClient`, `observe_openai`, `softprobe.langchain`, and `softprobe.propagation`
- [Vercel AI guide](/en/blackbox/vercel-ai-sdk)
- [OBI Config v2 reference](https://opentelemetry.io/docs/zero-code/obi/configure/config-v2/)

<style scoped>
.sp-arch-diagram {
  margin: 1.5rem 0;
  padding: 1.5rem;
  border-radius: 14px;
  border: 1px solid var(--sp-border);
  background: var(--sp-surface);
}

.sp-arch-flow {
  display: grid;
  grid-template-columns: 1fr auto 1fr auto 1fr;
  align-items: stretch;
  gap: 0.75rem;
}

.sp-arch-card {
  display: flex;
  flex-direction: column;
  padding: 1.15rem 1.15rem 1rem;
  border-radius: 11px;
  border: 1px solid var(--sp-border);
  background: var(--sp-canvas);
  box-shadow: 0 2px 8px rgba(37, 31, 25, 0.04);
}

.sp-arch-card-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 0.75rem;
}

.sp-arch-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: 9px;
  background: var(--vp-c-brand-soft);
  color: var(--sp-brand);
}

.sp-arch-icon svg {
  width: 20px;
  height: 20px;
}

.sp-arch-port {
  font-family: var(--sp-font-mono);
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--sp-muted);
  padding: 0.15rem 0.5rem;
  border-radius: 999px;
  border: 1px solid var(--sp-border);
  background: var(--sp-surface);
}

.sp-arch-title {
  font-size: 1rem;
  font-weight: 700;
  color: var(--sp-ink);
  line-height: 1.3;
}

.sp-arch-runtime {
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--sp-brand);
  margin-top: 0.15rem;
}

.sp-arch-desc {
  font-size: 0.84rem;
  color: var(--sp-body);
  line-height: 1.45;
  margin: 0.45rem 0 0.9rem;
}

.sp-arch-badges {
  margin-top: auto;
  padding-top: 0.75rem;
  border-top: 1px dashed var(--sp-border);
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
}

.sp-inst-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  padding: 0.22rem 0.55rem;
  border-radius: 6px;
  font-family: var(--sp-font-mono);
  font-size: 0.72rem;
  font-weight: 600;
  line-height: 1.3;
}

.sp-inst-badge svg {
  width: 13px;
  height: 13px;
  flex-shrink: 0;
}

.sp-inst-sdk {
  background: rgba(184, 114, 78, 0.14);
  color: var(--sp-brand-dark);
  border: 1px solid rgba(184, 114, 78, 0.32);
}

.dark .sp-inst-sdk {
  color: var(--sp-brand-light);
}

.sp-inst-ebpf {
  background: rgba(45, 122, 118, 0.12);
  color: #21635f;
  border: 1px solid rgba(45, 122, 118, 0.3);
}

.dark .sp-inst-ebpf {
  background: rgba(78, 178, 172, 0.15);
  color: #79d2cc;
  border-color: rgba(78, 178, 172, 0.32);
}

.sp-arch-arrow {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: var(--sp-muted);
  padding: 0 0.15rem;
}

.sp-arch-arrow-label {
  font-family: var(--sp-font-mono);
  font-size: 0.68rem;
  font-weight: 600;
  letter-spacing: 0.03em;
  color: var(--sp-muted);
  margin-bottom: 0.15rem;
}

.sp-arch-arrow svg {
  width: 38px;
  height: 14px;
}

.sp-arch-legend {
  margin-top: 1rem;
  padding-top: 0.85rem;
  border-top: 1px solid var(--sp-border);
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem 1.5rem;
  font-size: 0.8rem;
  color: var(--sp-body);
}

.sp-arch-legend-item {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
}

.sp-inst-dot {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  flex-shrink: 0;
}

.sp-inst-dot-sdk {
  background: var(--sp-brand);
}

.sp-inst-dot-ebpf {
  background: #2d7a76;
}

.dark .sp-inst-dot-ebpf {
  background: #79d2cc;
}

@media (max-width: 820px) {
  .sp-arch-flow {
    grid-template-columns: 1fr;
  }

  .sp-arch-arrow {
    padding: 0.25rem 0;
  }

  .sp-arch-arrow svg {
    transform: rotate(90deg);
  }
}
</style>
