# Test a booking in the native iOS app

## Prepare an iPhone Simulator

On a Mac, complete the [shared setup](/en/ui-testing/mobile-first-test#setup). Install Xcode and an iOS Simulator runtime. The recorded run used Xcode 27.2 and iOS 27.2. The SwiftUI app targets iOS 17 or later.

Open Simulator and boot an iPhone. Run `xcrun simctl list devices booted` and check that it lists your iPhone. If the list is empty, select an iPhone in Simulator's **File > Open Simulator** menu.

## Run the test

From the `demo-ota` directory, run:

```sh
node scripts/mobile-booking-test.mjs --target native-ios
```

The command builds and installs the SwiftUI app. Maestro searches for flights and selects a returned fare. After sandbox payment the app displays **Booking confirmed**, the confirmation number, and the booking ID.

<img src="/img/ui-testing/mobile/native-ios.png" width="300" alt="Native iOS confirmation screen showing confirmation number 7OVS6J and the booking ID.">

The recorded iPhone booking returned confirmation `7OVS6J` for booking `BK1795943870183`. Your booking gets its own values. [Original demo screenshots](https://github.com/softprobe/demo-ota/tree/main/apps/mobile/screenshots)

If `xcrun` cannot find `simctl`, select the installed Xcode in **Xcode > Settings > Locations > Command Line Tools**. If search fails, check that Docker can reach the demo airline. [Backend and network setup](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/backend-contract.md)
