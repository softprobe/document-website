# Your first mobile booking test

Watch Maestro book a flight from London Heathrow to Paris Charles de Gaulle. It checks for a selectable flight, chooses a fare, submits fictional traveler details, and pays with a sandbox card. The test passes when the app shows **Booking confirmed**.

## Set up your computer {#setup}

1. Install Git, Node.js, JDK 21, Docker, and the [Maestro CLI](https://docs.maestro.dev/maestro-cli/how-to-install-maestro-cli). Set `JAVA_HOME` to your JDK directory and start Docker. The recorded app runs used Node.js 26.7.0 and Maestro 2.12.1.
2. Get the demo and check your tools in a terminal.

   ```sh
   git clone https://github.com/softprobe/demo-ota.git
   cd demo-ota
   docker info
   node --version
   maestro --version
   ```

3. Choose the guide for the app you want to test. If a developer has already prepared the tools and booted the emulator or simulator, start at **Run the test** on that page.

   | App | Device |
   | --- | --- |
   | [Native Android](/en/ui-testing/mobile-first-test-android) | Android Emulator |
   | [Native iOS](/en/ui-testing/mobile-first-test-ios) | iPhone Simulator on macOS |
   | [React Native](/en/ui-testing/mobile-first-test-react-native) | Android Emulator or iPhone Simulator |

## What the test uses

The test command builds the demo's Java backend, starts it in Docker on an available port, and connects the app. Each run starts with a fresh local database. It asks the hosted demo airline for available flights and books one of the returned fares. Allow internet access to `spair.softprobe.ai`. Use only the supplied fictional passenger details and test card. The demo's payment sandbox handles the authorization.

Maestro follows the same scripted actions on each run. You need no model key, Blackbox account, in-app SDK, or backend tracing. No screen content goes to a model, and there are no model charges. Running the command again makes a new booking. Maestro does not read or write an `.e2e/cache` action cache.

## Read the test result

The terminal prints the folder containing the test results. Open the selected target's `junit.xml` for its pass or failure, and the confirmation screenshot to see what appeared on the device. A successful booking also writes its booking ID and confirmation number to `bookings.json`. You can compare them with the results on screen.

## Watch an automated booking

<video controls playsinline preload="metadata" style="max-width: 24rem; width: 100%; height: auto;">
  <source src="/videos/ui-testing/mobile-travel-booking.mp4" type="video/mp4">
  <track kind="captions" src="/videos/ui-testing/mobile-travel-booking.en.vtt" srclang="en" label="English" default>
  <track kind="captions" src="/videos/ui-testing/mobile-travel-booking.zh.vtt" srclang="zh" label="中文">
</video>

The Android recording shows Maestro searching for a flight, entering traveler details, and filling in the sandbox payment form. It ends before payment submission. Each platform guide has a confirmation screenshot from a completed booking. [App versions, devices, and booking records](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/verification.md)

The screen check ends at confirmation. To check a backend request or use a recorded session to write a test, follow the [mobile capture guide](/en/ui-testing/mobile#travel-ota-capture).
