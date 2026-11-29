# 测试原生 Android 应用的机票预订

## 准备模拟器

完成[通用环境配置](/zh/ui-testing/mobile-first-test#setup)。安装 JDK 21 和 Android Studio。在 SDK Manager 中安装 Android SDK Platform 35、Platform-Tools 和 Android Emulator。将 `ANDROID_HOME` 指向 SDK 目录，并将其 `platform-tools` 子目录加入 `PATH`。

在 Device Manager 中创建并启动 Android 15（API 35）的 Pixel 模拟器。等到主屏幕出现，运行 `adb devices`，确认模拟器状态为 `device`。

## 运行测试

在 `demo-ota` 目录下运行：

```sh
node scripts/mobile-booking-test.mjs --target native-android
```

命令会构建并安装 Kotlin 应用。搜索后，屏幕应显示 **Available flights**。Maestro 选择航班和票价，提交预订并付款。随后应用显示 **Booking confirmed** 和 Java 服务返回的确认号。

<img src="/img/ui-testing/mobile/native-android.png" width="300" alt="原生 Android 应用的预订确认页，显示确认号 ZZED0R 和预订编号。">

图中这次 Android 预订的确认号是 `ZZED0R`，预订编号是 `BK1795943693467`。每次预订都会生成新的编号。[示例应用原始截图](https://github.com/softprobe/demo-ota/tree/main/apps/mobile/screenshots)

如果 Gradle 找不到 SDK，请在运行测试的终端中检查 `ANDROID_HOME`。如果搜索失败，请确认 Docker 正在运行且电脑能访问演示航空服务。[后端与网络配置](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/backend-contract.md)
