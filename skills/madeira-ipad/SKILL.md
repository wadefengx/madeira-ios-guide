---
name: madeira-ipad
description: 在 iPad 或 iPhone 上判断 iOS 18 和老设备兼容性、首次安装 Madeira、原地升级、续签、迁移设备、启用 JIT、导入 Windows 游戏、保留 Xbox 键位和排查掉签。含真三国无双4 Special 案例。
---

# Madeira 安装、升级与续签

> Release 中的 LocalDevVPN 1.3.0 标有 `DO-NOT-INSTALL`，主程序和 VPN 扩展均未通过验签。仅供归档，不要安装、重签或授予 VPN 权限。

**仅续签先分流**　所有系统直接读 [仅续签](references/update.md)，保持版本，不进入下列安装或配对流程。

**先读 [系统兼容性分流](references/compatibility.md)**。保留原系统。18.x 只按该页实验流程，跳过本页常规 1–3；17.x 及以下停止安装 0.3.30。未确认版本不写设备。仅续签保持版本。下面的常规安装面向 26 和 27。

**已有安装**先看[升级、续签和保留键位](references/update.md)。**首次安装**按下方 1–5 走。无法打开时查[故障表](references/troubleshooting.md)。无双手柄见[独立案例](references/dw4.md)。

2026-12-29 核对 [0.3.30 安装说明](https://github.com/willfaust/Madeira/tree/v0.3.30)。上游面向 iOS / iPadOS 26 及以上。mini 8 实测同团队更新和启动；iPhone 18 Pro Max / iOS 27.3.1 实测免费开发签名首装、已有 LocalDevVPN 1.3.0 开 JIT，并运行《真三国无双 4 Special》，机主确认可玩。该机纯蜂窝时 LocalDevVPN 的 JIT 回环失败，实际加入 Wi-Fi 后成功；Wi-Fi 不需要能上互联网。飞行模式下若 LocalDevVPN 已连接，回环仍可用，重新打开 Madeira 后点 Play 也会自动启用 JIT（13:08 日志：无互联网但回环、JIT 与游戏启动均成功）；若隧道尚未连接，飞行模式里无法新建（LocalDevVPN #31）。从游戏库点 Play 会自动启用 JIT，没手动点 Enable JIT 不等于没用 JIT。JIT 启用后在本次 Madeira 进程内可跨断网保留，换游戏要上划重开并重新启用。其他型号、全新设备的 LocalDevVPN 获取和 WireGuard 路线仍需现场验证。后续先查[最新正式版](https://github.com/willfaust/Madeira/releases/latest)与对应标签的说明。下文 iPhone 与 iPad 操作相同，系统入口按设备名称对应。

## 给接手的 Agent

先确认设备型号、系统、电脑平台、Madeira 版本与安装来源、游戏名称、已到哪一步、是否有旧数据。能只读查到的就自己查。多台设备时请机主确认目标。没有设备权限时逐步指导，当前步骤只问一个能决定下一步的问题。

沿用机主授权范围。只问原因时只读。登录、验证码、信任、VPN 授权由机主在本机操作。已有安装按机主要求确认备份范围，换团队、删除、覆盖已有数据、改游戏程序前先说明影响并取得相应授权。不要索取或外发账号、配对文件、私钥、原始日志或游戏文件。遇到版本不符或未找到存档，停止相关写入，继续只读定位。

## 1　准备

- 备好可信的 Mac 或 Windows 电脑、数据线、机主自己的 Apple 账号、可联网的 iPad 和有权使用的游戏。先检查可用空间能容纳游戏完整目录和拷贝过程的临时文件。
- 新设备使用自己的开发签名、配对与 VPN 配置。不要沿用其他设备的描述文件、配对文件或专用续签脚本。旧机保留到新机启动、读档和手柄验收结束。
- 从 [Madeira Releases](https://github.com/willfaust/Madeira/releases) 取目标版本 IPA。若提供 SHA-256，Mac 用 `shasum -a 256 Madeira.ipa`，Windows PowerShell 用 `Get-FileHash .\Madeira.ipa -Algorithm SHA256`。与同版本发布值不一致就停。

## 2　安装并确认能打开

**没有 LocalDevVPN**　先准备 Wi-Fi 和 [WireGuard](https://apps.apple.com/us/app/wireguard/id1441195209)。按 [SideStore 官方准备页](https://docs.sidestore.io/docs/installation/prerequisites) 下载 SideStore.conf，用 WireGuard 的 + → 从文件导入，机主确认 VPN 授权。已有可用的 SideStore 隧道可跳过导入。仅装 WireGuard 或 AltStore 不够。

1. 从准备页按电脑平台安装 iloader，接线解锁并信任电脑。机主登录 Apple 账号，选择目标设备 → Install SideStore (Stable)。按[官方图文步骤](https://docs.sidestore.io/docs/installation/install)完成开发者信任和开发者模式。登录报错时不要反复重试。
2. 打开 WireGuard 的 SideStore 隧道，再打开 SideStore 0.7.0+，允许本地网络。进入 Settings → User Customizations，开启 EMProxy (WireGuard) Server，点 Restart Now，再打开 SideStore。使用和 iloader 一致的账号。
3. 进入 My Apps，点 SideStore 旁边的天数，确认能手动刷新。失败先排查 Wi-Fi、隧道与 EMProxy，不要继续安装 Madeira。以后用 SideStore 安装、更新、刷新时也要保持连接。

**已有 SideStore 或 AltStore**　可在 Sources 点 +，使用[对应版本官方 README 的订阅地址](https://github.com/willfaust/Madeira/tree/v0.3.30#install)，核对来源后安装。后续在原工具刷新。需要 WireGuard 时按 [SideStore 官网](https://sidestore.io/) 先完成 SideStore 设置。

**电脑直装 IPA**　下面以 [Sideloadly](https://sideloadly.io/) 为例。Mac 开发签名可参考[签名核对表](references/update.md)。上游 0.3.30 教程新增电脑端 [Levada 0.2.2](https://github.com/camhoc/Levada/releases/tag/v0.2.2)，为 2026-12-27 发布的未签名测试版，Apple 账号登录尚未确认，已装 SideStore 或 AltStore 的设备不要用。未实测，不作默认路线。

1. 从工具官网安装电脑端及其要求的 Apple 驱动。USB 连接，解锁并信任电脑，确认工具能选中目标 iPad。
2. 选择 Madeira IPA、目标设备和机主自己的 Apple 账号。使用开发签名，保留应用扩展，点击 Start，按本机提示验证。遇到移除扩展的提示，应保留 JITHelper、MemoryHost。若工具不能保留，先查其支持情况。
3. 若系统要求，进入「设置 → 隐私与安全性 → 开发者模式」，开启、重启并按提示确认。再到「设置 → 通用 → VPN 与设备管理」核对并信任自己的开发者身份。保持联网。
4. 打开 Madeira，看到游戏库或首次设置界面才算安装成功。记下安装工具、版本和签名到期日期。免费签名通常约 7 天，到期前用原工具刷新并核对新期限。

## 3　配对并启用 JIT

先进入 Madeira 的 Settings → JIT。Automatic 在已安装 StikDebug 时可能选择它。为方便排错，明确选定一条路径，记录当前方式。[上游 JIT 指南](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md)

- **系统 27 且提供 Pair in Madeira**。选 Built-in StikJIT，打开 Wi-Fi，允许本地网络。进入 JIT setup → Pair in Madeira，随即切到系统「设置 → 隐私与安全性 → 开发者模式 → Pair with Madeira」，输入 Madeira 通知显示的配对码。返回确认已配对。
- **没有该入口或系统 26**。按 [StikDebug 配对指南](https://github.com/StikDebug/StikDebug-Guide/blob/main/pairing_file.md) 在可信电脑为这台设备生成配对文件。在 Madeira 的 JIT setup → Import pairing file 导入。若使用外部 StikDebug，则导入到 StikDebug，并在 Madeira 选它。重新配对后用最新文件。
- **已有 LocalDevVPN**。若手机正在使用蜂窝数据，先让 iPhone 实际加入一个 Wi-Fi 网络（只打开 WLAN 未关联不行，Wi-Fi 不需要能上互联网），再连接 LocalDevVPN 回 Madeira。若 LocalDevVPN 已连接，飞行模式或完全无网络时回环仍可用，重新打开 Madeira 后点 Play 也会自动启用 JIT；若隧道尚未连接，飞行模式里无法新建，需先实际加入 Wi-Fi 或退出飞行模式；见[故障表](references/troubleshooting.md#offline-wifi)。上游记录该 App 已下架，新设备无需寻找来路不明的安装包。没有现成 Wi-Fi 时可用旅行路由器、另一部手机热点或电脑 Internet Sharing 提供无需互联网的普通 Wi-Fi 热点。
- **没有 LocalDevVPN**。已配置并自刷新成功时保持隧道和 SideStore 后台连接即可。尚未导入隧道的现有 SideStore 用户按[上游 WireGuard 路线](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md#wireguard-instead-of-localdevvpn)，连 Wi-Fi，使用已设置好的 SideStore 0.7.0+ 和 [WireGuard](https://apps.apple.com/us/app/wireguard/id1441195209)。在 SideStore 的 Settings → User Customizations 将 Export WireGuard Config 分享至 WireGuard，由机主允许 VPN。开启 EMProxy (WireGuard) Server，点 Restart Now，重开 SideStore 并保持后台运行。在 WireGuard 打开 SideStore 隧道。仅安装 WireGuard 无法完成此步骤。
- **验证**。内置方案点 Check setup，等待匹配的开发者磁盘映像挂载。两条路径均从 Madeira 点 Enable JIT。外部 StikDebug 按跳转提示完成。

分别检查配对、JIT、Memory+。0.3.30 以 JIT 开启为试跑条件，Memory+ 取决于签名，单独记录。若 JIT 有红项，先查[故障表](references/troubleshooting.md)，不要承诺大型游戏可运行。下次冷启动若 JIT 失效，若手机正在用蜂窝数据则先实际加入一个 Wi-Fi 网络，再连所选 VPN，重新启用 JIT。从游戏库点 Play 时 Madeira 会自动启用 JIT（`[jit-on-play]`），没手动点 Enable JIT 不等于没启用；判断以日志为准。JIT 启用后可在本次 Madeira 进程内跨断网保留；默认一进程只跑一个 Wine 会话，换游戏要重开并重新启用 JIT。

## 4　导入游戏

**本地目录**　在电脑上准备完整、已安装或可直接运行的 Windows 游戏目录。保留数据、影片、语言包等相对路径。用「文件」App 将整个目录复制到「我的 iPad → Madeira → wine → drive_c → Games → 游戏名」。Games 可自建。等复制完成，核对目录大小和关键文件。回到 Madeira 游戏库点 **+**，选择该目录内真正的游戏主程序。不要只复制 exe，也不要把卸载器、驱动、更新器当作入口。只有安装包时先按发行方说明在支持的平台安装，确认是否允许迁移。

**Steam**　在支持该功能的版本从游戏库选 Sign in to Steam，由机主登录并选已拥有的游戏下载安装。冲突时先保留本地和云端两个版本。需要独立启动器、在线验证或特定驱动的游戏可能无法运行。[游戏库说明](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/LIBRARY.md)

**Steam 语言包**　游戏详情 → Steam → **Game language** 只保存首选语言，不会自动安装语言包。选好后必须在 **Installed language** 下方点 **`Download in <语言>`**（如 **`Download in 繁體中文`**），等校验和下载完成，并确认 **Installed language** 已更新，再启动游戏。单游戏选择会覆盖全局设置；只提供繁体的游戏在全局简体下会回退成英语，应给该游戏单独选 **繁體中文** 并下载。这与 **Compatibility → Windows language**（只控制 Wine 代码页和字体）不是同一项。若启动后仍是旧语言，按[故障表](references/troubleshooting.md)核对 `Installed language`，不要改 `appmanifest` 或游戏文件。

## 5　试跑与交付

1. 先用默认设置进标题画面。再进一个能操作的场景，检查画面、声音和输入。黑屏时记录停在哪一帧。
2. 需要手柄时，先在系统蓝牙连上，优先用默认或 XInput 路径进入游戏；没反应再在该游戏设置选 XInput and DirectInput，彻底退出游戏后重新启动。以启动日志和真机结果为准，不把库中的 `controllerMode` 字段直接当作已生效的路径。老游戏可能需要屏幕键盘进入按键设置。只支持键盘的游戏可在 Madeira 选键盘映射，单独检查菜单和战斗。
3. 在空槽保存，正常退出游戏，重启后读取并核对进度。再做一次断开电脑后的冷启动。把可离线游玩、无需电脑启动和无需续签分别记录。
4. 向机主交付设备与版本、启动入口、已验证项、未验证项、备份位置、回退方法和下次续签日期。遇到故障按[报告模板](references/troubleshooting.md#report)保留最小复现信息。

## 如何交给别人的 Harness

保留整个 `madeira-ipad/` 目录。支持本地 Skills 的工具将它放入自己的技能目录，例如 Codex 的 `~/.codex/skills/madeira-ipad/SKILL.md`，重新加载会话。其他工具可直接读取本文件和 references 文件夹。可复制下面的提示。

> 使用 $madeira-ipad，先确认我的设备、现有数据和目标游戏。从第一个还没通过的步骤继续。需要我在 iPad 上操作时告诉我具体点哪里，完成后分别说明安装、JIT、游戏、输入、重启读档的结果。
