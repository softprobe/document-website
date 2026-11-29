# Test a booking in the native Android app

## Prepare an emulator

Complete the [shared setup](/en/ui-testing/mobile-first-test#setup). Install JDK 21 and Android Studio. In SDK Manager, install Android SDK Platform 35, Platform-Tools, and Android Emulator. Set `ANDROID_HOME` to your SDK directory and add its `platform-tools` directory to your `PATH`.

In Device Manager, create and start a Pixel running Android 15 (API 35). Wait for the home screen. Run `adb devices` and check that the emulator is listed as `device`.

## Run the test

From the `demo-ota` directory, run:

```sh
node scripts/mobile-booking-test.mjs --target native-android
```

The command builds and installs the Kotlin app. Watch for **Available flights** after the search. Maestro selects a flight and fare, submits the booking, and pays. The app shows **Booking confirmed** with the number returned by the Java service.

<img src="/img/ui-testing/mobile/native-android.png" width="300" alt="Native Android confirmation screen showing confirmation number ZZED0R and the booking ID.">

The recorded Android booking returned confirmation `ZZED0R` for booking `BK1795943693467`. Expect different values on your device. [Original demo screenshots](https://github.com/softprobe/demo-ota/tree/main/apps/mobile/screenshots)

If Gradle reports that it cannot find the SDK, check `ANDROID_HOME` in the same terminal. If search fails, check that Docker is running and the host can reach the demo airline. [Backend and network setup](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/backend-contract.md)
