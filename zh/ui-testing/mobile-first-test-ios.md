# 测试原生 iOS 应用的机票预订

## 准备 iPhone 模拟器

在 Mac 上完成[通用环境配置](/zh/ui-testing/mobile-first-test#setup)。安装 Xcode 和 iOS 模拟器运行时。截图中的测试使用 Xcode 27.2 和 iOS 27.2。SwiftUI 应用支持 iOS 17 及以上版本。

打开 Simulator 并启动一台 iPhone。运行 `xcrun simctl list devices booted`，确认列表中有这台设备。如果列表为空，请从 Simulator 的 **File > Open Simulator** 菜单中选择一台 iPhone。

## 运行测试

在 `demo-ota` 目录下运行：

```sh
node scripts/mobile-booking-test.mjs --target native-ios
```

命令会构建并安装 SwiftUI 应用。Maestro 搜索航班，并选择搜索结果中的票价。沙盒支付成功后，应用显示 **Booking confirmed**、确认号和预订编号。

<img src="/img/ui-testing/mobile/native-ios.png" width="300" alt="原生 iOS 应用的预订确认页，显示确认号 7OVS6J 和预订编号。">

图中这次 iPhone 预订的确认号是 `7OVS6J`，预订编号是 `BK1795943870183`。运行测试时会生成新的编号。[示例应用原始截图](https://github.com/softprobe/demo-ota/tree/main/apps/mobile/screenshots)

如果 `xcrun` 找不到 `simctl`，请在 **Xcode > Settings > Locations > Command Line Tools** 中选中已安装的 Xcode。如果搜索失败，请检查 Docker 能否访问演示航空服务。[后端与网络配置](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/backend-contract.md)
