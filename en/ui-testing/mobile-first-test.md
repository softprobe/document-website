# Your first mobile UI test

Use a coding agent to create a mobile UI test with Softprobe UI Testing. The agent reads the demo app as a reference and writes an `@softprobe/e2e/mobile` test in your test project. You review and run that test against the unchanged app and Java backend.

## Before you start

Install Git, Node.js 24.8 or newer, Docker, and a coding agent that can read the demo app source. The mobile runtime also needs Android Studio and an Android emulator, or Xcode and an iOS Simulator.

Clone the demo app source to a location your coding agent can read:

```sh
git clone https://github.com/softprobe/demo-ota.git
```

Keep your test project in its own directory. Give the coding agent read-only access to the demo app source. Ask it to write only test configuration and test files in your test project.

## Choose an app

The test uses stable accessibility identifiers shared by the native Android, native iOS, and React Native apps. Build the app you want to test, then follow its guide to generate a test for that platform.

| App | Guide |
| --- | --- |
| Native Android | [Generate and run a test](/en/ui-testing/mobile-first-test-android) |
| Native iOS | [Prepare the app and generate a test](/en/ui-testing/mobile-first-test-ios) |
| React Native | [Prepare the app and generate a test](/en/ui-testing/mobile-first-test-react-native) |

## What the generated test does

The coding agent reads the app's stable test IDs and writes a test that searches for a flight, selects a returned fare, enters fictional traveler details, and pays with the demo card. The test checks that the app displays **Booking confirmed**.

The test runner makes no model calls because the generated test uses locators instead of `agent.act`. The runner needs no model key or `.e2e/cache` files. The example config disables mobile action capture and uses no Blackbox sink. The run sends the fictional booking to the plain Java service in Docker, which requests live demo inventory from `spair.softprobe.ai` and authorizes payment through its sandbox.

Your coding agent reads the source files named in your prompt. Its provider may process that source and prompt under the provider's data policy. The test run itself sends no screen content to a model.

The app guides contain screenshots from completed verification bookings. Each run creates its own booking and confirmation number.
