# Prepare the React Native app for a generated UI test

Use the [mobile booking tutorial](/en/ui-testing/mobile-first-test) to have a coding agent generate a locator-based test in your test project. This page gives the React Native build details for that test.

## Prepare the device

Complete the [shared setup](/en/ui-testing/mobile-first-test). For the recorded builds, use Node.js 26.7.0 and npm 11.19.0.

- **Android Emulator.** Install JDK 21 and Android Studio. In SDK Manager, install SDK Platform 37, Build Tools 36.0.0, NDK 27.1.12297006, CMake 3.22.1, and Platform-Tools. Set `ANDROID_HOME`, then start an Android 15 (API 35) emulator. Confirm `adb devices` lists it as `device`.
- **iPhone Simulator.** On a Mac, install Xcode 27.2, the iOS 27.2 Simulator runtime, and CocoaPods 1.17.0. Boot an iPhone and confirm `xcrun simctl list devices booted` lists it.

## Build the app

Install the app dependencies from its source directory:

```sh
cd /path/to/demo-ota/apps/mobile/react-native
npm install
```

Build the Android simulator app:

```sh
npx expo prebuild --platform android --no-install
(cd android && ./gradlew assembleDebug)
```

The APK is `android/app/build/outputs/apk/debug/app-debug.apk`. Set `ANDROID_APK_PATH` to its absolute path in your test project.

Build the iOS Simulator app:

```sh
cd /path/to/demo-ota/apps/mobile/react-native
npx expo prebuild --platform ios --no-install
cd ios && pod install
cd ..
xcodebuild -workspace ios/TravelOTA.xcworkspace \
	-scheme TravelOTA \
	-sdk iphonesimulator \
	-destination 'generic/platform=iOS Simulator' \
	-derivedDataPath /tmp/travel-ota-rn-derived \
	CODE_SIGNING_ALLOWED=NO build
```

The app is `/tmp/travel-ota-rn-derived/Build/Products/Debug-iphonesimulator/TravelOTA.app`. Set `IOS_APP_PATH` to its absolute path in your test project.

## Generate the test for your device

Both builds use bundle ID `dev.demoota.reactnative`. The app uses the same stable test IDs as the native Android app. Ask your coding agent to adapt the [Android test configuration](/en/ui-testing/mobile-first-test-android#ask-a-coding-agent-to-generate-the-test) for the target you built:

| Target | `platform` | App path variable | Device variable |
| --- | --- | --- | --- |
| Android Emulator | `"android"` | `ANDROID_APK_PATH` | `ANDROID_SERIAL` |
| iPhone Simulator | `"ios"` | `IOS_APP_PATH` | `IOS_SIMULATOR_UDID` |

Set `captureActions` to `false` and omit a Blackbox sink. The React Native app reads its local backend address from its build configuration. The Android Emulator uses `http://10.0.2.2:18080`; the iOS Simulator uses `http://127.0.0.1:18080`.

Start the same plain Java Docker image used in the [Android tutorial](/en/ui-testing/mobile-first-test-android#start-the-java-backend) before running the generated test.

| Android Emulator | iPhone Simulator |
| --- | --- |
| <img src="/img/ui-testing/mobile/react-native-android.png" width="265" alt="React Native on Android showing booking confirmation 3WF1YG."> | <img src="/img/ui-testing/mobile/react-native-ios.png" width="265" alt="React Native on iOS showing booking confirmation KX1ZAT."> |

These screenshots show completed demo bookings. [App versions, devices, and verification records](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/verification.md)

If the Android device opens the Expo development menu, check that the debug app built successfully. If a build fails, check the SDK versions above and the [React Native build instructions](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/react-native/README.md).
