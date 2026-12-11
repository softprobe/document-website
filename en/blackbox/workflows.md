---
title: Blackbox how-tos
---

# Blackbox how-tos

Follow a failed checkout from capture to diagnosis. Start with a sample, then use the same steps with your own app, coding agent, and teammates.

## Investigate a sample failure locally {#try-a-failed-checkout}

1. Start `./bin/blackbox up` with the default ports. See [Run on your machine](/en/blackbox/getting-started#run-on-your-machine) for the download.
2. Download <a href="/examples/blackbox/sample-checkout.py" download>sample-checkout.py</a> and run `python3 sample-checkout.py` in a second terminal. It sends a synthetic checkout failure to your local Blackbox instance.
3. Open the printed Explorer link. The trace starts at `checkout` and shows HTTP `502` for `POST /checkout`. Select the `payments` server span for `POST /authorize` if it is not already selected.
4. In **Response**, look for HTTP `503` and `processor_unavailable`. This is the downstream failure that led to the checkout error.

If you opened Explorer before sending the sample, open **Traces** and select **Run query** after the script prints a trace ID. Choose the `POST /checkout` trace with that ID.

## Confirm your app's first session {#confirm-your-first-session}

1. Point your app's OpenTelemetry exporter at Blackbox. For local OTLP/HTTP, use `http://127.0.0.1:4318` as the base endpoint. For Managed Cloud, use the exporter settings and Workspace Ingestion Key in [Quick start](/en/blackbox/getting-started).
2. Give each instrumented service a distinct `service.name` and propagate the same session ID across the parts of the user journey you want to see together. See [Session](/en/blackbox/concepts#session).
3. Run one action you can recognize later, such as submitting a checkout or asking your agent to book a trip. In Explorer, open **Sessions**, select **Refresh**, and open the session from that run.
4. Check the request or agent turn you just made. If you instrumented multiple parts, check that their activity appears in the same session. Open a backend span and check its response status and any captured payload.

If you see no session, check the workspace and exporter endpoint, then send a fresh request. If one service is missing, look for its spans in **Traces**. If its spans arrived separately, check that the app passes the same session ID to that service.

## Investigate a session with your coding agent {#investigate-with-mcp}

1. Connect your coding agent to Blackbox MCP. For a local instance, use `http://127.0.0.1:8090/mcp`. For Managed Cloud, [connect and sign in from your agent](/en/blackbox/coding-agent-skills).
2. Give your agent the session link from Explorer or its session ID. Ask a question that names the outcome you want to check.

   > Use Blackbox to investigate this session. Why did the assistant say payment succeeded? Find the relevant tool call and payment response. Link to the exact failing span in Explorer and say which part of the answer the trace supports.

3. Open the link and inspect the selected span. Check the service, operation, and response against the agent's explanation. If the agent returns IDs, open the trace and select the span with the cited ID.

If the agent finds no matching session, check the workspace and session ID in Explorer. If a service or payload is missing, verify its capture before drawing a conclusion about that part of the request.

## Share the exact span with a teammate {#share-a-span}

1. In your team's Explorer, open the trace and select the span you want your teammate to inspect.
2. Copy the browser URL after selecting the span. A trace link includes `trace` and `span` query parameters.
3. Send the URL and name the evidence you want them to see. For the sample failure, that is `payments` returning HTTP `503` on `POST /authorize`.
4. Have your teammate select the same workspace if needed and open the link. The link should open the trace with the same span selected.

## Check a self-hosted workspace {#check-self-hosted}

1. Start the executable with [the PostgreSQL self-hosting example](/en/blackbox/self-hosting#run-one-server-with-postgresql). Use a persistent directory for the Parquet warehouse.
2. Point an instrumented app at the server's OTLP/HTTP traces endpoint, such as `http://127.0.0.1:8090/v1/traces` for the loopback example. Send a request and open its trace in Explorer.
3. Connect your agent to `/mcp` on the same server. Ask it to find that trace by ID and confirm that it can read the response status.
4. After restarting the server with the same catalog and warehouse, reopen the trace URL. The recorded spans should still be available.

For a team deployment, configure server authentication and HTTPS before sharing the Explorer and MCP URLs. Send telemetry from apps to the configured ingest endpoint with a Workspace Ingestion Key.
