---
title: Check a self-hosted workspace
---

# Check a self-hosted workspace

1. Start the executable with [the PostgreSQL self-hosting example](/en/blackbox/self-hosting#run-one-server-with-postgresql). Use a persistent directory for the Parquet warehouse.
2. Point an instrumented app at the server's OTLP/HTTP traces endpoint, such as `http://127.0.0.1:8090/v1/traces` for the loopback example. Send a request and open its trace in Explorer.
3. Connect your agent to `/mcp` on the same server. Ask it to find that trace by ID and confirm that it can read the response status.
4. After restarting the server with the same catalog and warehouse, reopen the trace URL. The recorded spans should still be available.

For a team deployment, configure server authentication and HTTPS before sharing the Explorer and MCP URLs. When you enable authenticated ingestion, give apps a Workspace Ingestion Key.
