# 为原生 iOS 应用准备生成式 UI 测试

按照[移动端预订测试教程](/zh/ui-testing/mobile-first-test)，让 coding agent 在你的测试项目中生成定位器测试。本页介绍该测试使用的原生 iOS 构建方式。

## 构建模拟器应用

在 Mac 上安装 Xcode 和 iOS 模拟器运行时。启动一台 iPhone 模拟器，并运行 `xcrun simctl list devices booted` 确认列表中包含该设备。

从示例应用源代码构建：

```sh
cd /path/to/demo-ota/apps/mobile/native-ios
xcodebuild -project NativeTravel.xcodeproj \
	-scheme NativeTravel \
	-destination 'generic/platform=iOS Simulator' \
	-derivedDataPath build build
```

模拟器应用位于 `build/Build/Products/Debug-iphonesimulator/NativeTravel.app`。应用的 bundle ID 是 `dev.demoota.ios`。在测试项目中，将 `IOS_APP_PATH` 设为该应用的绝对路径。

启动与 [Android 教程](/zh/ui-testing/mobile-first-test-android#start-the-java-backend)相同的纯 Java Docker 镜像。iOS 模拟器通过 `http://127.0.0.1:18080` 访问后端。

在生成的配置中，将 `platform` 设为 `"ios"`，`bundleId` 设为 `dev.demoota.ios`，并将 `appPath` 设为 `process.env.IOS_APP_PATH`。将 `captureActions` 设为 `false`，不配置 Blackbox sink。应用和 Java 后端保持不变。

应用使用与 Android 示例相同的稳定测试 ID。请 coding agent 复用[生成的 Android 测试](/zh/ui-testing/mobile-first-test-android#ask-a-coding-agent-to-generate-the-test)中的预订流程，并将平台和应用目标改为 iOS。

<img src="/img/ui-testing/mobile/native-ios.png" width="300" alt="原生 iOS 预订确认页，显示确认号 7OVS6J 和预订编号。">

这张截图来自一次已完成的 iPhone 示例预订。[应用版本、设备和验证记录](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/verification.md)

如果 `xcrun` 找不到 `simctl`，请在 **Xcode > Settings > Locations > Command Line Tools** 中选中已安装的 Xcode。
