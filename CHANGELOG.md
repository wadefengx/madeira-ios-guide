# 版本记录

## 2026-12-29 · iPhone 真机基础可玩

- 真机新增 **iPhone 18 Pro Max / iOS 27.3.1**：以免费开发签名安装 Madeira 0.3.30 build 330，使用机主已有的 LocalDevVPN 1.3.0 成功开启 JIT。只读迁入 iPad 上正在使用的《真三国无双 4 Special》目录、按键与存档后，机主确认「可以玩了」。
- 运行日志记录游戏 present、60 Hz 窗口及 XInput 的 A、B、左摇杆输入；完整战斗与结算、主动存读档、长稳、脱机冷启动和续签未在本轮逐项验收，不外推到其他 iPhone 或系统版本。详细范围更新在[设备与游戏矩阵](docs/12-设备与游戏兼容性矩阵.md)、[手柄说明](docs/06-手柄适配.md)和受管 Skill。
- 免费签名不包含需要额外权限的 VPN 扩展；不要把本案例理解为免费自签了 LocalDevVPN。新设备没有可用 LocalDevVPN 时仍按本指南走 SideStore + WireGuard。

## 2026-12-29 · Steam 游戏语言包提示

- 补充 `Game language` 只保存选择、必须再点 `Download in <语言>` 安装语言包，并在 `Installed language` 确认生效后再启动的步骤。
- 记录只提供繁体的游戏在全局简体下会回退英语的案例，并区分 `Compatibility → Windows language` 的代码页与字体设置。0.3.30 build 330 真机确认《NARUTO SHIPPUDEN: Ultimate Ninja STORM 4》切换成功。

## 2026-12-28 · LocalDevVPN 归档

在原 Release 单独标记 LocalDevVPN 1.3.0 验签失败的副本。[归档说明](ipa/README.md)列出文件名和摘要。原有两个安装包及其校验清单不变。

## 2026-12-28 · 基线更新到 0.3.30

- 全部教程、Skill、工具菜单 6 和 ipa 目录改为 Madeira 0.3.30 build 330，SHA-256 `258c344a…d8dc68466`。0.3.23 IPA 不再随包。
- 组件最低系统（主程序 18.0、JITHelper 26.0、DXMTNative 27.2）、权限与扩展结构与 0.3.23 相同，18.x 仍是外部 StikDebug 实验路线。上游 18 提示的连接方式改写为 LocalDevVPN。
- 上游安装教程新增 Levada 0.2.2。它是未签名测试版，登录未经确认，本包仅标注，不作默认路线。
- 参考机 iPad mini 8 已从 0.3.23 原地升级到 0.3.30，六项文件哈希一致并能启动。新版 JIT、手柄和游戏实战未验证。

## 2026-12-28 · 随包安装文件

新增 [ipa 目录与摘要清单](ipa/README.md)。GitHub 版只在 Release 提供 Madeira 和可选的 StikDebug。没有使用这些副本执行安装或开启 VPN。

## 2026-12-28 · 老设备检查

增加离线设备表、菜单 5 和固定版本下载菜单 6、USB 型号分流和本地 IPA 检查。按 0.3.23 源码与包元数据补充 18.x 外部 JIT 试验、保留系统和低负载验证。尚无 18.x 真机结论。

## 2026-12-28 · 首版

- 对照 Madeira 0.3.23 build 323，提供中文教程、Agent 指令、可独立复制的 Skill、辅助工具和示例。
- 参考实测来自一台 iPad mini 8 的 Mac 开发签名环境。0.3.6 → 0.3.23 原地升级、续签、打开应用和六项文件哈希核对通过。该机使用 LocalDevVPN。手柄实战来自旧版。
- 此包不含个人签名工程。尚未用本包在新设备或 Windows 实机完成安装，WireGuard、自动刷新、跨设备恢复及新版游戏实战需另验。后续版本以实际发布说明为准。
