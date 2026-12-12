# Prepare the native iOS app for a generated UI test

Use the [mobile booking tutorial](/en/ui-testing/mobile-first-test) to have a coding agent generate a locator-based test in your test project. This page gives the native iOS build details for that test.

## Build the simulator app

On a Mac, install Xcode and an iOS Simulator runtime. Boot an iPhone simulator and confirm that `xcrun simctl list devices booted` lists it.

Build the app from the demo source checkout:

```sh
cd /path/to/demo-ota/apps/mobile/native-ios
xcodebuild -project NativeTravel.xcodeproj \
	-scheme NativeTravel \
	-destination 'generic/platform=iOS Simulator' \
	-derivedDataPath build build
```

The simulator app is `build/Build/Products/Debug-iphonesimulator/NativeTravel.app`. Use bundle ID `dev.demoota.ios` and set `IOS_APP_PATH` to that absolute path in your test project.

Start the same plain Java Docker image used in the [Android tutorial](/en/ui-testing/mobile-first-test-android#start-the-java-backend). The iOS Simulator reaches the backend at `http://127.0.0.1:18080`.

In the generated config, set `platform` to `"ios"`, use `dev.demoota.ios` as `bundleId`, and set `appPath` to `process.env.IOS_APP_PATH`. Set `captureActions` to `false` and omit the Blackbox sink. The app and Java backend stay unchanged.

The app uses the same stable IDs as the Android example. Your coding agent can reuse the booking flow from the [generated Android test](/en/ui-testing/mobile-first-test-android#ask-a-coding-agent-to-generate-the-test), with `platform` and the app target changed to iOS.

<img src="/img/ui-testing/mobile/native-ios.png" width="300" alt="Native iOS booking confirmation screen showing confirmation number 7OVS6J and a booking ID.">

This screenshot shows a completed iPhone demo booking. [App versions, devices, and verification records](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/verification.md)

If `xcrun` cannot find `simctl`, select the installed Xcode in **Xcode > Settings > Locations > Command Line Tools**.
