# 在 Android 上生成并运行移动端测试

使用 coding agent 为原生 Android 示例应用创建 `@softprobe/e2e/mobile` 测试。Agent 会在独立项目中编写测试。你可以先检查生成的代码，再用 Softprobe UI Testing 针对未经修改的应用和 Java 后端运行测试。

## 准备模拟器和应用

完成[通用配置](/zh/ui-testing/mobile-first-test)。安装 JDK 21 和 Android Studio。在 SDK Manager 中安装 Android SDK Platform 35、Platform-Tools 和 Android Emulator。将 `ANDROID_HOME` 指向 SDK 目录，并将其 `platform-tools` 子目录加入 `PATH`。

在 Device Manager 中创建并启动 Android 15（API 35）的 Pixel 模拟器。运行 `adb devices`，确认模拟器状态为 `device`。

从示例应用源代码构建调试 APK：

```sh
cd /path/to/demo-ota/apps/mobile/native-android
./gradlew assembleDebug
```

APK 位于 `app/build/outputs/apk/debug/app-debug.apk`。创建测试时，请将应用源代码保持为只读。

## 启动 Java 后端 {#start-the-java-backend}

在另一个终端中启动已发布的纯 Java 镜像：

```sh
docker run -d --rm --name demo-ota-mobile-java \
	-p 127.0.0.1:18080:8080 \
	docker.io/softprobe/demo-ota:java
```

镜像包含现有 Java 服务和支付沙盒。Android 模拟器通过 `http://10.0.2.2:18080` 访问服务。应用和后端都不需要修改代码或配置。

## 创建测试项目

创建独立目录并安装测试运行器：

```sh
mkdir mobile-booking-tests
cd mobile-booking-tests
npm init -y
npm pkg set type=module
npm install -D @softprobe/e2e e2e@0.25.0 @e2e-dev/mobile@0.12.9
```

将 `ANDROID_APK_PATH` 设为构建的 APK 的绝对路径。如果连接了多台 Android 设备，请设置 `ANDROID_SERIAL`：

```sh
export ANDROID_APK_PATH="/path/to/demo-ota/apps/mobile/native-android/app/build/outputs/apk/debug/app-debug.apk"
export ANDROID_SERIAL="emulator-5554"
```

## 请 coding agent 生成测试 {#ask-a-coding-agent-to-generate-the-test}

向 Agent 提供 demo-ota 源代码检出目录的完整路径。让它只读检查 Android 应用，以及移动端[后端契约](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/backend-contract.md)。使用以下提示词：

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

检查生成的文件。配置应指向构建的 APK，测试应使用应用的稳定测试 ID。`e2e.config.ts` 应设置 Android 目标并关闭操作采集：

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

生成的测试会从 `@softprobe/e2e/mobile` 导入 `{ expect, test }`：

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

测试使用定位器和虚构资料。运行时不会调用模型或导出移动操作。

## 运行生成的测试

在测试项目中运行：

```sh
E2E_TELEMETRY_DISABLED=1 npx e2e run
```

测试会安装 APK、预订返回的航班，并在 **Booking confirmed** 出现时通过。每次运行的预订编号和确认号都不同。

<img src="/img/ui-testing/mobile/native-android.png" width="300" alt="原生 Android 预订确认页，显示确认号 ZZED0R 和预订编号。">

这张截图来自一次已完成的 Android 示例预订。[应用版本、设备和验证记录](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/verification.md)

测试完成后，停止本地后端：

```sh
docker stop demo-ota-mobile-java
```

如果 Gradle 找不到 SDK，请在构建 APK 的终端检查 `ANDROID_HOME`。如果航班搜索失败，请确认 Docker 可以访问演示航空服务。[后端与网络配置](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/backend-contract.md)
