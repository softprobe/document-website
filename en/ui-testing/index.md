---
title: Softprobe UI Testing
---

# Softprobe UI Testing

A booking page says “Success”. Did the app also ask the email service to send a confirmation? A screen check alone cannot answer that.

Softprobe UI Testing supports AI-assisted end-to-end testing for web and mobile apps. For web, the `e2e` runner can use an AI model to perform actions you describe, such as searching for and booking a flight. For mobile, a coding agent can generate a scripted test that runs the app on an Android Emulator or iPhone Simulator. In both workflows, the test checks results you choose, such as available flights or a booking confirmation.

With Blackbox and backend tracing, a test can also check for the confirmation request and link to the related trace if the request is missing. You can add these checks to an existing Playwright test. This requires server-side setup and does not prove the email was delivered.

Start with a web or mobile UI test without setting up backend tracing. Add backend tracing when you also need to verify requests made by the app's server.

## Choose where to start

- **Use a coding agent (recommended):** [Pick a one-sentence prompt](/en/ui-testing/agent-quickstart) for web, mobile, backend API validation, or recorded sessions (`generate_e2e_test`).
- **Test a web app:** [Write your first AI-assisted web test](/en/ui-testing/classic-web-first-test) to search for flights and complete a booking.
- **Test a mobile app:** [Generate and run your first mobile UI test](/en/ui-testing/mobile-first-test) on an Android Emulator or iPhone Simulator.
- **Check backend requests:** [Add checks to an existing Playwright test](/en/ui-testing/web#playwright-fixture) or follow the [backend-check tutorial](/en/ui-testing/tutorial).
- **Start from a recorded session:** [Generate a test from recorded sessions](/en/ui-testing/from-sessions) using Explorer's **Copy test prompt** button.

## Web example: flight booking

This travel demo searches from London to Paris. A UI test can check that flights appear, then complete a booking and check the payment success message.

[Write your first web UI test](/en/ui-testing/classic-web-first-test) to check this journey.

![Flight search results in the travel demo](/img/ui-testing/travel-search-results.png)

The video shows the same demo booking with fictional passenger details and a test card. It is a browser walkthrough, not a recording of a passing automated test.

<video controls playsinline preload="metadata" width="1280" height="720" poster="/img/ui-testing/travel-booking-confirmation.png" style="width: 100%; height: auto;">
  <source src="/videos/ui-testing/travel-booking.mp4" type="video/mp4">
  <track kind="captions" src="/videos/ui-testing/travel-booking.en.vtt" srclang="en" label="English" default>
  <track kind="captions" src="/videos/ui-testing/travel-booking.zh.vtt" srclang="zh" label="中文">
  <a href="/videos/ui-testing/travel-booking.mp4">Download the booking walkthrough</a>
</video>

<details>
<summary>Video description</summary>
<p>The traveler selects London Heathrow and Paris Charles de Gaulle, searches, and selects a flight. They enter fictional passenger and contact details, confirm the booking, and pay with a test card. The demo displays a booking reference and a payment success message. There is no audio. The video does not verify email delivery.</p>
</details>

## Extend a test to check backend requests

A page can show “Success” even when the app did not request an email from its email service. Enable Softprobe tracing to check the server's request and inspect the related trace. A developer may need to enable tracing on the server. Checking the request does not prove the email was delivered.

- [Compare capture options](/en/ui-testing/frontend-instrumentation)
- [Follow the backend-check tutorial](/en/ui-testing/tutorial)
- [Generate a test from a recorded user flow](/en/ui-testing/from-sessions) (requires session capture)

Add the frontend SDK when you want to capture browser sessions, including manual test sessions, and use those recordings to generate tests.

For platform-specific options, see [web testing](/en/ui-testing/web) and [mobile testing](/en/ui-testing/mobile).
