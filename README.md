# Madeira for iPhone & iPad · 安装指南 / Setup Guide

**[简体中文](#简体中文)** · **[English](#english)**

[火影实测](#在-ipad-mini-上玩究极风暴-4) · [Naruto Storm 4 on iPad mini](#playing-naruto-storm-4-on-an-ipad-mini) · [English-only README](README.en.md)

## 简体中文

[快速开始](快速开始.txt) · [兼容性检查](docs/00-设备兼容性检查.md) · [常见问题](docs/08-常见问题.md)

这是我整理的 [Madeira](https://github.com/willfaust/Madeira) 非官方指南。你可以用 Mac 或 Windows 电脑安装 Madeira，在 iPhone 或 iPad 上本地运行自己的 PC 游戏，续签或升级时保留存档和手柄设置。

**先查机型和系统，保留当前系统。** 本指南以 [Madeira 0.3.30 build 330](https://github.com/willfaust/Madeira/releases/tag/v0.3.30) 为准，官方要求 iOS 或 iPadOS 26 及以上。使用[其他稳定版本](https://github.com/willfaust/Madeira/releases/latest)时，请先核对对应版本的说明。旧文件夹名 `maderia` 不影响使用，搜索应用请拼 **Madeira**。

> [!WARNING]
> Release 中标有 `DO-NOT-INSTALL` 的 LocalDevVPN 1.3.0 仅供归档。主程序和 VPN 扩展均未通过验签。不要安装、重签或授予 VPN 权限。新设备没有可用的 LocalDevVPN 时，参阅 [SideStore 和 WireGuard 配置](docs/01-安装前准备.md)。

### 从这里开始

| 你想做什么 | 操作步骤 |
| --- | --- |
| 第一次安装 | [安装前准备](docs/01-安装前准备.md) → [Mac](docs/02-Mac安装教程.md) 或 [Windows](docs/03-Windows安装教程.md) → [配对并启用 JIT](docs/04-JIT与VPN配置.md) |
| 运行游戏 | [从 Steam 安装或导入游戏](docs/05-游戏安装与导入.md) → [连接手柄](docs/06-手柄适配.md) → 新建存档，退出后重新读档 |
| 续签或升级 | [刷新签名或原地升级](docs/07-升级与续签.md)。保留现有安装，先核对备份。 |
| 能打开应用，游戏启动失败 | [检查配对、VPN 和 JIT](docs/04-JIT与VPN配置.md) · [按症状排查](docs/08-常见问题.md) |
| 换设备或准备卸载 | [备份、迁移与恢复](docs/09-卸载与数据恢复.md) |
| 使用旧设备 | [18.x 外部 StikDebug 实验路线](docs/10-iOS18旧系统适配.md)尚未通过真机验证。17.x 及更早系统请保留原环境，停止安装 0.3.30。[性能建议](docs/11-低配置设备性能优化.md) |

### 在 iPad mini 上玩究极风暴 4

我用搭载 A20 Pro 的 iPad mini 本地运行了 Steam 版《火影忍者疾风传：究极忍者风暴 4》。在这段 22 秒的佐助奥义实拍里，帧率大部分时间接近 60 FPS，短暂降至 55 FPS 左右。其他设备和长时间运行的表现还需要单独测试。

1. [配置 JIT](docs/04-JIT与VPN配置.md) 后，在 Madeira 的 **Store** 登录自己的 Steam 账号，从游戏库安装游戏。
2. 如果游戏语言不对，在游戏详情的 Steam 设置中选择 **Game language**，再点 **Download in …**，确认 **Installed language** 已更新后再启动。[语言包安装说明](docs/05-游戏安装与导入.md)
3. 先连接手柄，再点 **Play**。离开 Wi-Fi 后无法启动时，分别检查[本地隧道与 Steam 离线状态](docs/08-常见问题.md)。

### 下载和辅助工具

- [下载 Madeira 0.3.30 和可选的 StikDebug 3.4.0](https://github.com/wadefengx/madeira-ios-guide/releases/tag/madeira-0.3.30)。签名前请[核对 SHA-256](ipa/README.md)。源码 ZIP 不含 IPA、游戏或个人签名文件。
- [辅助工具](tools/README.md)可检查机型、比对文件和校验下载。无需 Python 也能按教程安装。
- [《真三国无双 4 Special》Xbox 手柄示例](examples/真三国无双4手柄配置.md)
- 想让 AI 协助时，用它打开整个仓库，粘贴 [AI 安装提示词](AI安装提示词.txt)。另见 [Agent 指引](AGENTS.md) · [带参考资料的 Skill](skills/madeira-ipad/SKILL.md) · [单文件 Skill](standalone/madeira-setup/SKILL.md)

免费开发签名通常约七天有效，请在签名工具里确认到期时间并提前设置提醒。不要分享密码、证书、重签包、个人配置、配对文件或原始日志。

### 真机验证范围

以下是截至 2026 年 12 月 29 日的实测结果，详细记录见[设备与游戏矩阵](docs/12-设备与游戏兼容性矩阵.md)和[版本记录](CHANGELOG.md)。

- **iPad mini 8** 验证了同团队原地升级和启动。Xbox 手柄实战来自 Madeira 0.3.6 上的《真三国无双 4 Special》。
- **iPhone 18 Pro Max，iOS 27.3.1** 使用免费开发签名首装了 Madeira 0.3.30，并沿用已有的 LocalDevVPN 1.3.0。纯蜂窝时 JIT 回环失败，加入 Wi-Fi 后恢复。保留 iPad 原始数据并迁入游戏、键位和存档后，日志记录到 60 Hz 窗口和 XInput 输入，机主确认基础可玩。
- **离线测试**。13:08 的日志显示，飞行模式下已有隧道仍连接。重开 Madeira 并点 **Play** 后自动启用 JIT，进入《真三国无双 4 Special》。12:26 和 12:59 的《究极风暴 4》日志包含 `[dock-offline]` 和离线验证记录，两次启动时设备均联网。
- **仍待验证**。完整战斗与结算、主动存读档、长时间运行和重启设备后冷启动均未逐项测试。隧道未连接时从飞行模式启动、Steam 完全离线启动和离线热点也有待验证。

---

## English

[Quick start](en/QUICKSTART.txt) · [Device check](en/docs/00-compatibility.md) · [Troubleshooting](en/docs/08-troubleshooting.md) · [简体中文](#简体中文)

This is my unofficial setup guide for [Madeira](https://github.com/willfaust/Madeira). It covers installing the app from a Mac or Windows PC, running your own games locally, and keeping your saves and controller settings when you renew or update.

**Start with [your device and OS](en/docs/00-compatibility.md).** This guide documents [Madeira 0.3.30, build 330](https://github.com/willfaust/Madeira/releases/tag/v0.3.30). Its published requirements start at iOS or iPadOS 26. If you use a [newer release](https://github.com/willfaust/Madeira/releases/latest), check the matching instructions first. Older folders named `maderia` still work. Search for the app as **Madeira**.

> [!WARNING]
> The LocalDevVPN 1.3.0 archive marked `DO-NOT-INSTALL` failed signature verification for both the app and its VPN extension. Do not install it, re-sign it or grant it VPN access. For a new setup without LocalDevVPN, see [SideStore and WireGuard](en/docs/01-preparation.md).

### Pick a starting point

| What you want to do | Where to start |
| --- | --- |
| Install Madeira for the first time | [Prepare your device](en/docs/01-preparation.md) → [Mac](en/docs/02-mac.md) or [Windows](en/docs/03-windows.md) → [Pair your device and enable JIT](en/docs/04-jit-and-vpn.md) |
| Play a game | [Install through Steam or import a Windows game](en/docs/05-games.md) → [Connect a controller](en/docs/06-controllers.md) → save in a new slot, quit and reload |
| Keep an existing setup working | [Renew the signature or update in place](en/docs/07-updates-and-renewal.md). Keep the current installation until you have verified your backup. |
| Find out why a game won't start | [Check pairing, VPN and JIT](en/docs/04-jit-and-vpn.md) · [Troubleshoot by symptom](en/docs/08-troubleshooting.md) |
| Change devices or remove the app | [Back up and restore your data](en/docs/09-recovery.md) |
| Use an older device | The [experimental 18.x setup with StikDebug](en/docs/10-ios-18.md) still needs device testing. On 17.x or earlier, keep your current setup and skip 0.3.30. [Performance tips](en/docs/11-performance.md) |

### Playing Naruto Storm 4 on an iPad mini

I ran the **Steam version of NARUTO SHIPPUDEN: Ultimate Ninja STORM 4** locally on an iPad mini with the A20 Pro chip. The counter stayed near 60 FPS for most of a 22-second clip of Sasuke's Ultimate Jutsu, with a brief dip into the mid-50s. Longer sessions and other devices may perform differently.

1. After [setting up JIT](en/docs/04-jit-and-vpn.md), open **Store** in Madeira. Sign in to your own Steam account and install the game from your library.
2. If the language is wrong, select **Game language** in the game's Steam settings, then **Download in …**. Check **Installed language** before launching. [Language pack instructions](en/docs/05-games.md)
3. Connect the controller before you press **Play**. If the game won't launch without Wi-Fi, check the [local tunnel and Steam offline status](en/docs/08-troubleshooting.md) separately.

### Downloads and optional tools

- [Download Madeira 0.3.30 and optional StikDebug 3.4.0](https://github.com/wadefengx/madeira-ios-guide/releases/tag/madeira-0.3.30). [Verify the SHA-256 checksums](en/ipa/README.md) before signing. The source ZIP contains no IPAs, games or personal signing files.
- [Run the optional tools in English](en/tools/README.md) to check a model, compare files or verify a download. You can follow the entire setup guide without Python.
- [Xbox controller example for Shin Sangokumusou 4 Special](en/examples/dw4-controller.md)
- Open the entire repository in your assistant and paste a [setup prompt](en/AI-PROMPT.txt). See also [Agent instructions](en/AGENTS.md) · [Skill with references](en/skills/madeira-ipad/SKILL.md) · [Single-file skill](en/standalone/madeira-setup/SKILL.md)

Free development signatures typically last about seven days. Check the actual expiry in your signing tool and set a reminder while the app still opens. Keep passwords, certificates, re-signed apps, personal settings, pairing records and private logs on your own device.

### What I tested

These results cover tests through December 29, 2026. See the [device and game matrix](en/docs/12-compatibility-matrix.md) and [release history](en/CHANGELOG.md) for details.

- **iPad mini 8.** In-place updates with the same signing team preserved the installation and the app opened. The Xbox controller test in *Shin Sangokumusou 4 Special* used Madeira 0.3.6.
- **iPhone 18 Pro Max on iOS 27.3.1.** I installed Madeira 0.3.30 with free development signing and used an existing LocalDevVPN 1.3.0 installation. JIT loopback failed on cellular alone and worked after joining Wi-Fi. After copying the game, bindings and saves without changing the iPad originals, I could play. The logs showed a 60 Hz window and XInput activity.
- **Offline tests.** At 13:08, the tunnel stayed connected in Airplane Mode. After I reopened Madeira, **Play** enabled JIT and launched *Shin Sangokumusou 4 Special*. Both *Storm 4* launches at 12:26 and 12:59 logged `[dock-offline]` and offline verification while the device was online.
- **Still unverified.** Full battles and results, manual saves and reloads, extended sessions, cold starts after a reboot, starting in Airplane Mode with the tunnel disconnected, fully offline Steam launches and offline hotspots.

[简体中文](#简体中文) · [Back to English](#english)
