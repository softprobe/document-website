# Test a booking in the React Native app

Complete the [shared setup](/en/ui-testing/mobile-first-test#setup) and choose the device you want to test. Both targets build the Expo application locally. Use Node.js 26.7.0 and npm 11.19.0 to match the recorded builds.

## Prepare your device

- **Android Emulator.** Install JDK 21 and Android Studio. In SDK Manager, install SDK Platform 37, Build Tools 36.0.0, NDK 27.1.12297006, CMake 3.22.1, and Platform-Tools. Set `ANDROID_HOME` to the SDK directory and add its `platform-tools` directory to `PATH`. Start an Android 15 (API 35) emulator and confirm that `adb devices` lists it as `device`.
- **iPhone Simulator.** Use a Mac with Xcode, an iOS Simulator runtime, and CocoaPods. The recorded build used Xcode 27.2, iOS 27.2, and CocoaPods 1.17.0. Start an iPhone and confirm that `xcrun simctl list devices booted` lists it.

## Run the test

From the `demo-ota` directory, run the command for your device.

**Android**

```sh
node scripts/mobile-booking-test.mjs --target react-native-android
```

**iOS**

```sh
node scripts/mobile-booking-test.mjs --target react-native-ios
```

Maestro selects a flight from **Available flights** and chooses a fare. After the app accepts the fictional traveler details and sandbox payment, Maestro checks for **Booking confirmed**.

| Android Emulator | iPhone Simulator |
| --- | --- |
| <img src="/img/ui-testing/mobile/react-native-android.png" width="265" alt="React Native on Android showing confirmation W4IGIV."> | <img src="/img/ui-testing/mobile/react-native-ios.png" width="265" alt="React Native on iOS showing confirmation A4D20D."> |

The Android booking was `BK1795941734152` with confirmation `W4IGIV`; the iOS booking was `BK1795941967961` with confirmation `A4D20D`. Your values can differ. [Original demo screenshots](https://github.com/softprobe/demo-ota/tree/main/apps/mobile/screenshots)

If the native build fails, check the SDK versions or run `pod --version` for iOS. If the device opens the Expo development menu, check the build output for Metro connection errors. [React Native build instructions](https://github.com/softprobe/demo-ota/tree/main/apps/mobile/react-native)
