# Generate and run a mobile test on Android

Use a coding agent to create an `@softprobe/e2e/mobile` test for the native Android demo app. The agent writes the test in a separate project. You run that generated test with Softprobe UI Testing against the unchanged app and Java backend.

## Prepare the emulator and app

Complete the [shared setup](/en/ui-testing/mobile-first-test). Install JDK 21 and Android Studio. In SDK Manager, install Android SDK Platform 35, Platform-Tools, and Android Emulator. Set `ANDROID_HOME` to your SDK directory and add its `platform-tools` directory to `PATH`.

In Device Manager, create and start a Pixel running Android 15 (API 35). Run `adb devices` and confirm that the emulator is listed as `device`.

Build the debug APK from the demo app source:

```sh
cd /path/to/demo-ota/apps/mobile/native-android
./gradlew assembleDebug
```

The APK is `app/build/outputs/apk/debug/app-debug.apk`. Keep this app source read-only while you create the test.

## Start the Java backend {#start-the-java-backend}

In another terminal, start the published plain Java image:

```sh
docker run -d --rm --name demo-ota-mobile-java \
	-p 127.0.0.1:18080:8080 \
	docker.io/softprobe/demo-ota:java
```

The image contains the existing Java service and payment sandbox. The Android emulator reaches it at `http://10.0.2.2:18080`. The app and backend need no code or configuration changes.

## Create a test project

Create a directory for the generated test and install the runner packages:

```sh
mkdir mobile-booking-tests
cd mobile-booking-tests
npm init -y
npm pkg set type=module
npm install -D @softprobe/e2e e2e@0.25.0 @e2e-dev/mobile@0.12.9
```

Set `ANDROID_APK_PATH` to the absolute path of the APK you built. Set `ANDROID_SERIAL` when more than one Android device is connected:

```sh
export ANDROID_APK_PATH="/path/to/demo-ota/apps/mobile/native-android/app/build/outputs/apk/debug/app-debug.apk"
export ANDROID_SERIAL="emulator-5554"
```

## Ask a coding agent to generate the test {#ask-a-coding-agent-to-generate-the-test}

Give the agent the full path to your demo app checkout. Ask it to inspect the Android app and the mobile [backend contract](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/backend-contract.md) as read-only references. Use this prompt:

```text
Read /path/to/demo-ota/apps/mobile/native-android and
/path/to/demo-ota/apps/mobile/backend-contract.md as read-only references.
In the current test project, create e2e.config.ts and
tests/booking.e2e.ts for @softprobe/e2e/mobile. Write files only in this
test project. Do not change the demo app or Java backend.

Target the Android emulator and app package dev.demoota.android. Read the
stable test IDs from the app source. Configure softprobeMobile with
platform "android", captureActions false, and appPath from
ANDROID_APK_PATH. Do not configure a Blackbox sink or use the trace fixture.

Write a locator-based test that installs and opens the app, searches for
flights, selects the first returned flight and fare, enters fictional
traveler details and the demo sandbox card, taps Pay, and checks for the
Booking confirmed screen. Do not use agent.act or add a model provider.
```

Review the generated files. The configuration should point to the built APK and the test should use the app's stable IDs. A test can look like this:

`e2e.config.ts` should set up the Android target without enabling action export:

```ts
import type { E2EConfig } from "e2e";
import { softprobeMobile } from "@softprobe/e2e/mobile";

const android = softprobeMobile({
	platform: "android",
	device: process.env.ANDROID_SERIAL,
	captureActions: false,
});

export default {
	projectId: "travel-mobile-booking",
	workers: 1,
	retries: 0,
	tests: "tests/**/*.e2e.ts",
	targets: [{
		name: "android",
		engine: android,
		app: {
			bundleId: "dev.demoota.android",
			appPath: process.env.ANDROID_APK_PATH,
		},
	}],
	reporters: ["list"],
} satisfies E2EConfig;
```

The generated test imports `{ expect, test }` from `@softprobe/e2e/mobile`:

```ts
import { expect, test } from "@softprobe/e2e/mobile";

test("books a flight", async ({ app, device, screen }) => {
	await device.installApp();
	await app.open();
	await screen.getByTestId("searchFlights").tap();
	await expect(screen.getByText("Available flights")).toBeVisible();

	const flight = screen.getByTestId("selectFlight").first();
	await screen.scrollUntilVisible(flight);
	await flight.tap();
	const fare = screen.getByTestId("chooseFare").first();
	await screen.scrollUntilVisible(fare);
	await fare.tap();

	for (const [id, value] of [
		["firstName", "Alex"],
		["lastName", "Morgan"],
		["passportNumber", "TEST123456"],
		["nationality", "US"],
		["email", "travel-demo@example.com"],
		["phone", "15550101000"],
	] as const) {
		const field = screen.getByTestId(id);
		await screen.scrollUntilVisible(field);
		await field.fill(value);
		await device.dismissKeyboard();
	}

	await screen.scrollUntilVisible(screen.getByTestId("continueToPayment"));
	await screen.getByTestId("continueToPayment").tap();
	for (const [id, value] of [
		["cardNumber", "4111111111111111"],
		["nameOnCard", "Alex Morgan"],
		["expiryDate", "12/28"],
		["securityCode", "123"],
	] as const) {
		const field = screen.getByTestId(id);
		await screen.scrollUntilVisible(field);
		await field.fill(value);
		await device.dismissKeyboard();
	}

	await screen.scrollUntilVisible(screen.getByTestId("pay"));
	await screen.getByTestId("pay").tap();
	await expect(screen.getByTestId("bookingConfirmed")).toBeVisible();
});
```

The test uses locators and fictional values. It makes no model calls at runtime and does not export mobile actions.

## Run the generated test

Run the test from the test project:

```sh
E2E_TELEMETRY_DISABLED=1 npx e2e run
```

The test installs the APK, books a returned flight, and passes when **Booking confirmed** appears. The booking ID and confirmation number will differ on each run.

<img src="/img/ui-testing/mobile/native-android.png" width="300" alt="Native Android booking confirmation screen showing confirmation number ZZED0R and a booking ID.">

This screenshot shows a completed Android demo booking. [App versions, devices, and verification records](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/verification.md)

Stop the local backend when the test finishes:

```sh
docker stop demo-ota-mobile-java
```

If Gradle cannot find the SDK, check `ANDROID_HOME` in the same terminal where you built the APK. If the flight search fails, confirm Docker can reach the demo airline. [Backend and network setup](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/backend-contract.md)
