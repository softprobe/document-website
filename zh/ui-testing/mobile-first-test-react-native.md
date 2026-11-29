# 为 React Native 应用准备生成式 UI 测试

按照[移动端预订测试教程](/zh/ui-testing/mobile-first-test)，让 coding agent 在你的测试项目中生成定位器测试。本页介绍 React Native 构建方式。

## 准备设备

完成[通用配置](/zh/ui-testing/mobile-first-test)。已有构建记录使用 Node.js 26.7.0 和 npm 11.19.0。

- **Android 模拟器。** 安装 JDK 21 和 Android Studio。在 SDK Manager 中安装 SDK Platform 37、Build Tools 36.0.0、NDK 27.1.12297006、CMake 3.22.1 和 Platform-Tools。设置 `ANDROID_HOME`，然后启动 Android 15（API 35）模拟器。运行 `adb devices`，确认设备状态为 `device`。
- **iPhone 模拟器。** 在 Mac 上安装 Xcode 27.2、iOS 27.2 模拟器运行时和 CocoaPods 1.17.0。启动一台 iPhone，并运行 `xcrun simctl list devices booted` 确认列表中包含该设备。

## 构建应用

在应用源代码目录中安装依赖：

```sh
cd /path/to/demo-ota/apps/mobile/react-native
npm install
```

构建 Android 模拟器应用：

```sh
npx expo prebuild --platform android --no-install
(cd android && ./gradlew assembleDebug)
```

APK 位于 `android/app/build/outputs/apk/debug/app-debug.apk`。在测试项目中，将 `ANDROID_APK_PATH` 设为该 APK 的绝对路径。

构建 iOS 模拟器应用：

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

应用位于 `/tmp/travel-ota-rn-derived/Build/Products/Debug-iphonesimulator/TravelOTA.app`。在测试项目中，将 `IOS_APP_PATH` 设为该应用的绝对路径。

## 为设备生成测试

两个构建都使用 bundle ID `dev.demoota.reactnative`，并使用与原生 Android 示例相同的稳定测试 ID。请 coding agent 根据已构建的目标修改 [Android 测试配置](/zh/ui-testing/mobile-first-test-android#ask-a-coding-agent-to-generate-the-test)：

| 目标 | `platform` | 应用路径变量 | 设备变量 |
| --- | --- | --- | --- |
| Android 模拟器 | `"android"` | `ANDROID_APK_PATH` | `ANDROID_SERIAL` |
| iPhone 模拟器 | `"ios"` | `IOS_APP_PATH` | `IOS_SIMULATOR_UDID` |

将 `captureActions` 设为 `false`，不配置 Blackbox sink。React Native 应用从构建配置读取本地后端地址。Android 模拟器使用 `http://10.0.2.2:18080`，iOS 模拟器使用 `http://127.0.0.1:18080`。

运行生成的测试前，请启动 [Android 教程](/zh/ui-testing/mobile-first-test-android#start-the-java-backend)中的纯 Java Docker 镜像。

| Android 模拟器 | iPhone 模拟器 |
| --- | --- |
| <img src="/img/ui-testing/mobile/react-native-android.png" width="265" alt="Android 上的 React Native 应用显示确认号 3WF1YG。"> | <img src="/img/ui-testing/mobile/react-native-ios.png" width="265" alt="iOS 上的 React Native 应用显示确认号 KX1ZAT。"> |

这些截图来自已完成的示例预订。[应用版本、设备和验证记录](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/verification.md)

如果 Android 设备打开 Expo 开发菜单，请确认调试应用已成功构建。如果构建失败，请检查上面的 SDK 版本和 [React Native 构建说明](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/react-native/README.md)。
