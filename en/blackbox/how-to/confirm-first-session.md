---
title: Confirm your app's first session
---

# Confirm your app's first session

1. Send spans to Blackbox [directly](/en/blackbox/how-to/send-otlp-directly) or [through a Collector](/en/blackbox/how-to/send-otlp-with-collector).
2. Give each instrumented service a distinct `service.name` and propagate the same session ID across the parts of the user journey you want to see together. See [Session](/en/blackbox/concepts#session).
3. Run one action you can recognize later, such as submitting a checkout or asking your agent to book a trip. In Explorer, open **Sessions**, select **Refresh**, and open the session from that run.
4. Check the request or agent turn you just made. If you instrumented multiple parts, check that their activity appears in the same session. Open a backend span and check its response status and any captured payload.

If you see no session, check the workspace and exporter endpoint, then send a fresh request. If one service is missing, look for its spans in **Traces**. If its spans arrived separately, check the session ID and trace context passed to that service.
