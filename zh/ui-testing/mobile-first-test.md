# 第一个移动端机票预订测试

用 Maestro 在模拟器上预订从伦敦希思罗机场到巴黎戴高乐机场的航班。测试会确认搜索结果中有可选航班，选择票价，提交虚构的旅客资料，再用沙盒测试卡付款。应用显示 **Booking confirmed** 时，测试通过。

## 准备电脑 {#setup}

1. 安装 Git、Node.js、JDK 21、Docker 和 [Maestro CLI](https://docs.maestro.dev/maestro-cli/how-to-install-maestro-cli)。将 `JAVA_HOME` 指向 JDK 目录并启动 Docker。已有的运行记录使用 Node.js 26.7.0 和 Maestro 2.12.1。
2. 在终端下载示例并检查工具。

   ```sh
   git clone https://github.com/softprobe/demo-ota.git
   cd demo-ota
   docker info
   node --version
   maestro --version
   ```

3. 按应用选择指南。如果开发人员已配置好工具并启动模拟器，测试人员可以直接从对应页面的“运行测试”开始。

   | 应用 | 测试设备 |
   | --- | --- |
   | [原生 Android](/zh/ui-testing/mobile-first-test-android) | Android 模拟器 |
   | [原生 iOS](/zh/ui-testing/mobile-first-test-ios) | macOS 上的 iPhone 模拟器 |
   | [React Native](/zh/ui-testing/mobile-first-test-react-native) | Android 或 iPhone 模拟器 |

## 数据与费用

测试命令会构建 Java 后端，用可用端口启动 Docker 容器，再让应用连接该服务。每次运行都使用全新的本地数据库。后端向在线演示航空服务查询航班，再按返回的票价预订。请确保可访问 `spair.softprobe.ai`。只使用示例提供的虚构旅客资料和测试卡，支付授权由示例的沙盒处理。

Maestro 每次都按脚本操作。无需模型密钥、Blackbox 账号、应用内 SDK 或后端跟踪。屏幕内容不会发给模型，也不产生模型费用。再次运行命令会发起新的预订。Maestro 不读写 `.e2e/cache` 动作缓存。

## 查看测试结果

终端会输出测试结果所在的目录。所选平台的 `junit.xml` 记录测试是否通过，确认截图保留了设备显示的最终画面。预订成功后，可以在 `bookings.json` 中找到预订编号和确认号，与屏幕上的结果对照。

## 观看自动化预订录屏

<video controls playsinline preload="metadata" style="max-width: 24rem; width: 100%; height: auto;">
  <source src="/videos/ui-testing/mobile-travel-booking.mp4" type="video/mp4">
  <track kind="captions" src="/videos/ui-testing/mobile-travel-booking.zh.vtt" srclang="zh" label="中文" default>
  <track kind="captions" src="/videos/ui-testing/mobile-travel-booking.en.vtt" srclang="en" label="English">
</video>

这段 Android 录屏展示 Maestro 搜索航班、填写旅客资料和输入沙盒付款信息，录屏在提交付款前结束。各平台指南中的确认截图来自已完成的预订。[查看应用版本、模拟器和预订结果](https://github.com/softprobe/demo-ota/blob/main/apps/mobile/verification.md)

如果还需要检查后端请求，或想根据录制的会话编写测试，请参阅[移动端采集指南](/zh/ui-testing/mobile#travel-ota-capture)。
