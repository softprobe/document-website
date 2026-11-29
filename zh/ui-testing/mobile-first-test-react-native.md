# 测试 React Native 应用的机票预订

完成[通用环境配置](/zh/ui-testing/mobile-first-test#setup)，然后选择要测试的平台。两个平台都在本机构建 Expo 应用。要与已有构建记录一致，请使用 Node.js 26.7.0 和 npm 11.19.0。

## 准备设备

- **Android 模拟器。** 安装 JDK 21 和 Android Studio。在 SDK Manager 中安装 SDK Platform 37、Build Tools 36.0.0、NDK 27.1.12297006、CMake 3.22.1 和 Platform-Tools。将 `ANDROID_HOME` 指向 SDK 目录，并将其 `platform-tools` 目录加入 `PATH`。启动 Android 15（API 35）模拟器，再用 `adb devices` 确认其状态为 `device`。
- **iPhone 模拟器。** 在 Mac 上安装 Xcode、iOS 模拟器运行时和 CocoaPods。已有的构建记录使用 Xcode 27.2、iOS 27.2 和 CocoaPods 1.17.0。启动一台 iPhone，再用 `xcrun simctl list devices booted` 确认列表中有这台设备。

## 运行测试

在 `demo-ota` 目录下，运行所选平台对应的命令。

**Android**

```sh
node scripts/mobile-booking-test.mjs --target react-native-android
```

**iOS**

```sh
node scripts/mobile-booking-test.mjs --target react-native-ios
```

Maestro 在 **Available flights** 中选择航班和票价。应用接收虚构的旅客资料并完成沙盒支付后，Maestro 检查屏幕上是否显示 **Booking confirmed**。

| Android 模拟器 | iPhone 模拟器 |
| --- | --- |
| <img src="/img/ui-testing/mobile/react-native-android.png" width="265" alt="Android 版 React Native 应用显示预订确认号 3WF1YG。"> | <img src="/img/ui-testing/mobile/react-native-ios.png" width="265" alt="iOS 版 React Native 应用显示预订确认号 KX1ZAT。"> |

Android 预订编号为 `BK1795944067526`，确认号为 `3WF1YG`；iOS 预订编号为 `BK1795944358956`，确认号为 `KX1ZAT`。实际运行时编号可能不同。[示例应用原始截图](https://github.com/softprobe/demo-ota/tree/main/apps/mobile/screenshots)

如果原生项目构建失败，请检查 Android SDK 版本，或在 iOS 上用 `pod --version` 核对 CocoaPods 版本。如果设备停在 Expo 开发菜单，请查看构建输出中的 Metro 连接错误。[React Native 构建说明](https://github.com/softprobe/demo-ota/tree/main/apps/mobile/react-native)
