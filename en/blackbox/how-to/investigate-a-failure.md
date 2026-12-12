---
title: Investigate a failure with full payloads
---

# Investigate a failure with full payloads

An agent can take the wrong action even when the backend returns HTTP `200`. In [the BillingAgent example on the Softprobe homepage](https://www.softprobe.ai/#explorer), the `billing-api` call to `POST /v1/credits` succeeds. Open the captured request body and check the approval field. The amount is $2,500 and `approved_by` is `null`. Follow the originating tool call from Trajectory into Session Graph and compare the request with your approval rule.

## Walk through a recorded flight booking

This captured Travel OTA demo session follows a flight search and booking. Play the recording and pause at each step.

<video controls playsinline preload="none" poster="/videos/blackbox/session-walkthrough.webp" aria-label="Blackbox flight-search walkthrough" style="display: block; width: 100%; height: auto; border-radius: 8px;">
  <source src="/videos/blackbox/session-walkthrough.mp4" type="video/mp4">
  <track kind="captions" src="/videos/blackbox/session-walkthrough.en.vtt" srclang="en" label="English" default>
</video>

1. At **0:00**, use **Web Replay** to see what the traveler saw while searching for a flight and booking it.
2. At **0:05**, open **Trajectory** and inspect the `travel_search` tool result. At **0:10**, look at the failed `travel_prepare` call. Its result says “Choose an offer returned by this session’s search.” The failure is in offer selection.
3. At **0:12**, use **Session Graph** to follow `travel_search` to `travel-ota` and the airline's `POST /ndc/v21.3/airshopping` span. At **0:17**, open the request and response bodies to see which offers the airline actually returned.

In your own session, open the span that contains the evidence and [share its exact link](/en/blackbox/how-to/share-a-span). To generate a full-stack session yourself, [run the instrumented travel demo](/en/blackbox/end-to-end-session-tracing).
