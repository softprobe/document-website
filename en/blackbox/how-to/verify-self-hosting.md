---
title: Check a self-hosted workspace
---

# Check a self-hosted workspace

After you [install Blackbox](/en/blackbox/self-hosting#choose-a-deployment), use the Explorer, MCP, and trace ingestion URLs for your deployment. A split Helm installation [uses separate Services](/en/blackbox/configuration#helm-services) for ingestion and queries.

1. [Send traces from your app](/en/blackbox/how-to/send-otlp-directly) to your OTLP/HTTP endpoint. Make a request to your app and open its trace in Explorer.
2. Connect your coding agent to your MCP endpoint. Ask it to find the trace by ID and read the response status.
3. Restart Blackbox with the same catalog and Parquet warehouse. Reopen the trace in Explorer and confirm that the recorded spans are still available.

For a team deployment, configure server authentication and HTTPS before sharing the Explorer and MCP URLs. When you enable authenticated ingestion, give apps a Workspace Ingestion Key.
