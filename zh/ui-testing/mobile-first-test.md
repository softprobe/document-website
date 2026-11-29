# 第一个移动端 UI 测试

使用 coding agent 为 Softprobe UI Testing 生成移动端 UI 测试。Agent 读取示例应用作为参考，并在你的测试项目中编写 `@softprobe/e2e/mobile` 测试。你可以先检查生成的代码，再用未经修改的应用和 Java 后端运行测试。

## 开始之前

安装 Git、Node.js 24.8 或更高版本、Docker，以及能够读取示例应用源代码的 coding agent。移动端运行环境还需要 Android Studio 和 Android 模拟器，或 Xcode 和 iOS 模拟器。

将示例应用源代码克隆到 coding agent 可以读取的位置：

```sh
git clone https://github.com/softprobe/demo-ota.git
```

将测试项目放在独立目录中。为 coding agent 提供示例应用源代码的只读访问权限。要求它只在测试项目中创建测试配置和测试文件。

## 选择应用

原生 Android、原生 iOS 和 React Native 应用使用相同的无障碍测试 ID。构建要测试的应用，然后按对应指南为该平台生成测试。

| 应用 | 指南 |
| --- | --- |
| 原生 Android | [生成并运行测试](/zh/ui-testing/mobile-first-test-android) |
| 原生 iOS | [准备应用并生成测试](/zh/ui-testing/mobile-first-test-ios) |
| React Native | [准备应用并生成测试](/zh/ui-testing/mobile-first-test-react-native) |

## 生成的测试会做什么

Coding agent 会读取应用中的稳定测试 ID，并编写一个测试。测试会搜索航班、选择返回的票价、填写虚构的旅客资料，并使用演示卡付款。测试会检查应用是否显示 **Booking confirmed**。

生成的测试使用定位器，不调用 `agent.act`，因此运行时不会调用模型。运行时不需要模型密钥或 `.e2e/cache` 文件。示例配置会关闭移动操作采集，也不设置 Blackbox sink。测试会将虚构的预订发送到 Docker 中的纯 Java 服务。该服务会向 `spair.softprobe.ai` 查询演示航班，并通过支付沙盒授权付款。

Coding agent 会读取提示词中指定的源文件。其模型服务商可能会按自身的数据政策处理这些源代码和提示词。测试运行本身不会将屏幕内容发送给模型。

应用指南中的截图来自已完成的验证预订。每次运行都会生成新的预订编号和确认号。
