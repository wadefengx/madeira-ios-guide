# Madeira 安装与维护指南

**简体中文** · [English guide](README.en.md) · [Naruto Storm 4 on iPad mini](README.en.md#playing-naruto-storm-4-on-an-ipad-mini)

> Release 中的 LocalDevVPN 1.3.0 标有 `DO-NOT-INSTALL`，主程序和 VPN 扩展均未通过验签。仅供归档，不要安装、重签或授予 VPN 权限。

**先查系统，再安装。** [兼容性检查](docs/00-设备兼容性检查.md) · [iOS / iPadOS 18 实验路线](docs/10-iOS18旧系统适配.md) · [老设备性能建议](docs/11-低配置设备性能优化.md) · [设备与游戏矩阵](docs/12-设备与游戏兼容性矩阵.md)

保留原系统。0.3.30 官方要求 26 以上，18.x 有外部 StikDebug 线索但未实机验证。17.x 及更早停止此版安装。

给第一次安装的机主和协助操作的 AI Agent。适用 iPhone、iPad，电脑可以是 Mac 或 Windows。版本基线 **0.3.30 build 330**。后续按[官方稳定版](https://github.com/willfaust/Madeira/releases/latest)核对，文件夹名 maderia 不影响使用，搜索应用请拼 **Madeira**。

| 你想做什么 | 从这里开始 |
| --- | --- |
| 第一次安装，不熟悉命令行 | [快速开始](快速开始.txt) → [安装前准备](docs/01-安装前准备.md) |
| 想让 AI 帮忙 | 用 AI 工具打开整个文件夹，粘贴 [AI 安装提示词](AI安装提示词.txt)。Agent 先读 [AGENTS.md](AGENTS.md) |
| 已装好，想续签或更新 | [升级与续签](docs/07-升级与续签.md)，不要先卸载 |
| 能打开但启动不了游戏 | [JIT 与 VPN](docs/04-JIT与VPN配置.md) · [故障排查](docs/08-常见问题.md) |
| 换设备、准备卸载 | [迁移与恢复](docs/09-卸载与数据恢复.md) |

**安装顺序**　[Mac](docs/02-Mac安装教程.md) 或 [Windows](docs/03-Windows安装教程.md) → [启用 JIT](docs/04-JIT与VPN配置.md) → [导入游戏](docs/05-游戏安装与导入.md) → [手柄](docs/06-手柄适配.md) → 退出后重新读档。

[可选辅助工具](tools/README.md) · [独立 Skill](skills/madeira-ipad/SKILL.md) · [无双手柄示例](examples/真三国无双4手柄配置.md) · [版本与验证范围](CHANGELOG.md)

[下载 Madeira 0.3.30 和可选的 StikDebug 3.4.0](https://github.com/wadefengx/madeira-ios-guide/releases/tag/madeira-0.3.30) · [校验说明](ipa/README.md)。源码 ZIP 不含 IPA。

**真机验证范围（2026-12-29）**　iPad mini 8 上已验证同团队更新、启动和 0.3.6 的《真三国无双 4 Special》Xbox 体验；iPhone 18 Pro Max（iOS 27.3.1）上已验证免费开发签名首装 Madeira 0.3.30 build 330、已有 LocalDevVPN 1.3.0 在纯蜂窝时 JIT 回环失败而实际加入 Wi‑Fi 后恢复、只读迁入 iPad 当前游戏目录与按键存档，以及实际启动到 60 Hz 且收到 XInput 输入，机主确认基础可玩。13:08 无互联网日志显示飞行模式下 LocalDevVPN 隧道仍连接时，重新打开 Madeira 会在 Play 时自动启用 JIT 并进入《真三国无双 4 Special》；《究极风暴 4》12:26、12:59 联网启动日志有 `[dock-offline]` 与离线验证记录。完整战斗、主动存读档、长稳、设备重启后的冷启动、隧道未连接时的飞行模式启动、Steam 完全离线启动与离线热点未逐项验收，不外推到其他型号。详见[设备与游戏矩阵](docs/12-设备与游戏兼容性矩阵.md)、[JIT 与 VPN](docs/04-JIT与VPN配置.md)与 [Xbox 与输入](docs/06-手柄适配.md)。

本包不含游戏或机主的个人签名资料。分享前不要混入自用重签包、配置、配对文件或日志。免费开发签名通常约七天，首次安装当天就记下刷新日期。
