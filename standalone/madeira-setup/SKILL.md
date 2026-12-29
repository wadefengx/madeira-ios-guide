---
name: madeira-setup
description: 在 Mac 或 Windows 上协助机主给 iPhone、iPad 安装 Madeira，判断 iOS 18 等旧系统兼容性，配置配对、VPN 和 JIT，排查启动问题，续签或原地更新并保留游戏、存档与 Xbox 手柄键位。也适用于用户把 Madeira 写作 maderia 的请求。
---

# Madeira 安装与维护

> Release 中的 LocalDevVPN 1.3.0 标有 `DO-NOT-INSTALL`，主程序和 VPN 扩展均未通过验签。仅供归档，不要安装、重签或授予 VPN 权限。

只需本文件。可将它交给能读 Markdown 的 Agent，或放入其技能目录的 `madeira-setup/SKILL.md`。需要联网获取安装工具和发行包，无需原作者的电脑、脚本或账号。

示例请求：“请按这份 Skill 检查我的设备，保留现有系统和数据，帮我安装 Madeira。遇到需要我本人操作的步骤，告诉我点哪里、成功后能看到什么。”

## 1. 先确定任务

先只读查看电脑平台、目标设备、系统完整版本、现有 Madeira 的版本和构建号、安装工具及机主希望保留的数据。能查到就不要重复问。多台设备时确认目标。无法读设备时，让机主查看「设置 → 通用 → 关于本机」，只需机型和系统版本。

- **仅咨询**：给出判断和缺口，不下载或写入。
- **仅续签**：任何系统都直接去第 5 节，完成后停止。不要顺便升级、重装或重新配对。
- **首次安装**：按第 2–4 节操作。**升级或换机**：先读第 5 节，再判断目标版本。
- **能打开但不能玩**：从第 4 节查最后成功的一步。不要把删除 App、还原或升级系统当作排障起点。

默认保留现有系统。只在本次授权范围内执行。登录、验证码、信任、开发者模式、VPN 授权由机主本人操作。不要索取密码、密钥、配对文件、设备唯一标识或完整日志。没有界面控制能力时，每次给一个可验证的步骤，等机主反馈再继续。

## 2. 判断兼容性与取包

普通首装先查 [Madeira 最新正式版](https://github.com/willfaust/Madeira/releases/latest) 及对应标签的安装说明。下面的判断来自 [0.3.30 build 330](https://github.com/willfaust/Madeira/releases/tag/v0.3.30)，换版本需重查。系统同时指 iOS 和 iPadOS。

| 当前系统 | 该版本的处理方式 |
| --- | --- |
| 27.x | 满足公开系统要求，优先尝试应用内配对 |
| 26.x | 满足公开系统要求，使用当前设备的配对文件 |
| 18.x | 官方安装指南范围外。先说明风险，机主接受后才尝试外部 StikDebug，不用内置 JIT |
| 17.x 及以下 | 主程序最低 18.0，停止安装此版，保留旧环境 |
| 未知、其他版本或型号与系统矛盾 | 查对应版本和机型支持情况，确认前不安装 |

**18.x 试验限定**：只取上面固定发行页的 `Madeira-0.3.30.ipa`，不用自动取最新版的源。SHA-256 应为 `258c344a07540876ceccacab9577ada3f82739b8e383059bbbd1f55d8dc68466`。主程序标注 18.0，JITHelper 要求 26.0，DXMTNative 标注 27.2。[上游代码](https://github.com/willfaust/Madeira/blob/v0.3.30/app/Madeira/JITSetup.swift#L1023-L1045) 提示旧系统选 StikDebug。部分扩展、图形组件仍可能失败，未证实 18.x 全流程可用。遇到拒装记录组件和错误码，停止安装，不篡改最低系统字段或删除全部扩展。

下载 IPA 后按实际路径替换下方文件名，对照同一版本官方摘要。摘要不符或来源不明时停止。不要使用他人重签包。

- Mac 终端：`shasum -a 256 "Madeira-0.3.30.ipa"`
- Windows PowerShell：`Get-FileHash -LiteralPath "Madeira-0.3.30.ipa" -Algorithm SHA256`

## 3. 首次安装，选一条路线

准备可传数据的 USB 线、Wi-Fi、机主自己的 Apple 账号和可用空间。安装和配对通常需要联网；启用 JIT 时若手机正在用蜂窝数据，需要实际加入一个 Wi-Fi，但该 Wi-Fi 不必能上外网。解锁并信任自己的电脑，在 Finder 或 Windows 的 Apple 设备管理工具中确认目标。仅使用机主自己的签名。

**没有 LocalDevVPN，优先 SideStore + WireGuard**

1. 按 [SideStore 准备页](https://docs.sidestore.io/docs/installation/prerequisites) 选择 Mac 或 Windows，安装对应驱动与 iloader。设备安装 [WireGuard](https://apps.apple.com/us/app/wireguard/id1441195209)，从准备页获取 SideStore.conf，用 + 从文件导入。已有可用隧道就不重复导入。
2. 按 [SideStore 安装图解](https://docs.sidestore.io/docs/installation/install)，在 iloader 登录，选设备及 Install SideStore (Stable)。按系统提示在「隐私与安全性 → 开发者模式」开启并重启确认，在「通用 → VPN 与设备管理」只信任自己的开发者身份。
3. 连 Wi-Fi，打开 WireGuard 中的 SideStore 隧道。打开 SideStore 0.7.0+，允许本地网络，在 Settings → User Customizations 开启 EMProxy (WireGuard) Server，点 Restart Now，重新打开。用原账号在 My Apps 点 SideStore 旁的天数，确认可以自刷新。失败先处理隧道或登录问题。
4. My Apps → + 选择已校验的本地 Madeira IPA。保持 SideStore 在后台。[WireGuard 图解](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/16-jit-with-wireguard.md)

**已有 LocalDevVPN 或正常使用的签名工具**

沿用已有工具。也可从 [Sideloadly 官网](https://sideloadly.io/) 下载对应版本。Windows 按官网提示核对网页版 iTunes 和 iCloud，未经同意不移除已有软件。确认 iDevice，拖入 IPA，用机主账号开发签名，点 Start。上游 0.3.30 教程新增电脑端 [Levada 0.2.2](https://github.com/camhoc/Levada/releases/tag/v0.2.2)。它是 2026-12-27 发布的未签名测试版，作者说明 Apple 账号登录尚未得到确认，并提示已装 SideStore 或 AltStore 的设备不要用它。本包未实测，不作为默认路线。完成后按提示启用开发者模式并信任自己的开发者身份。[LocalDevVPN 作者说明](https://github.com/jkcoxson/LocalDevVPN#download)指出自行侧载需付费开发者的 VPN 权限。曾下载过可查已购项目。不要让免费账号用户安装来源不明的 VPN IPA。

两条路线都要保留调试所需开发签名、JITHelper 与 MemoryHost。遇到强制移除扩展、账号连续报错或要求删除旧应用时暂停，核对安装工具和具体错误。看到 Madeira 游戏库或首次设置界面才算启动通过。

## 4. 配对、JIT 与试跑

先确认当前 VPN 路线可用，不同时开启多个 VPN。按 [Madeira JIT 指南](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md) 在 Settings → JIT 明确选择方式。

若手机正在使用蜂窝数据，或只打开 WLAN 没有关联网络，LocalDevVPN 的 JIT 回环会失败；先实际加入任一 Wi-Fi 网络（不需要互联网），再连 LocalDevVPN。从游戏库点 Play 时 Madeira 会自动启用 JIT，没手动点 Enable JIT 不等于没用 JIT。飞行模式或完全断网时，若 LocalDevVPN 已连接，回环仍可用，新开 Madeira 进程也能在 Play 时重新启用 JIT；若隧道尚未连接则无法在飞行模式里新建，需要先实际加入 Wi-Fi 或退出飞行模式。换游戏要上划重开 Madeira，会让 JIT 重新走启用流程；这不等于游戏可无 JIT 运行。没有可用 Wi-Fi 时，可用不接外网的旅行路由器或另一台设备热点提供真实 Wi-Fi 关联；普通未越狱 iPhone 没有自建 Wi-Fi AP 的公共 API，不要安装来源不明的“假 Wi-Fi”应用。

- **系统 27**：选 Built-in StikJIT，允许本地网络，点 JIT setup → Pair in Madeira。按提示进入系统「隐私与安全性 → 开发者模式 → Pair with Madeira」，由本人输入通知里的代码。无此入口时用配对文件。
- **系统 26**：用可信电脑按[配对说明](https://github.com/StikDebug/StikDebug/blob/main/PAIRING.md)为当前设备生成文件，在 Madeira 的 JIT setup → Import pairing file 导入。
- **系统 18 实验**：从 [StikDebug 官方仓库](https://github.com/StikDebug/StikDebug)确认支持当前小版本的安装方式与剩余签名名额。用 iloader 生成本机配对文件，导入 **StikDebug**。确认本机回环 VPN 和开发者磁盘映像就绪，在 Madeira 选择 StikDebug。不要使用内置配对。

内置方式先点 Check setup。所有路线都从 **Madeira** 点 Enable JIT。Paired、JIT、Memory+ 分开核对。JIT 未启用先查网络是否为纯蜂窝或未关联 Wi-Fi、配对记录、VPN、SideStore 后台服务和磁盘映像。Memory+ 受签名影响，关闭时先用轻量游戏，不能保证大型游戏运行。Steam 游戏若断网打不开，另查游戏详情是否已显示 “Can be played offline”；首次离线登录需要一次联网启动保存许可。

经授权后，把机主有权使用的完整 Windows 游戏目录复制到「文件 → 我的 iPhone 或 iPad → Madeira → wine → drive_c → Games → 游戏名」，游戏库点 + 选择主程序。手柄先连蓝牙，再进游戏。通常先试 XInput，老游戏可试 XInput and DirectInput，切换后彻底退出游戏再开。菜单与战斗分别试。老设备先用低画质或游戏支持的 720p、30 FPS。用新槽保存，正常退出后读档，再断开电脑冷启动。

Steam 游戏切换语言时，**Game details → Steam → Game language** 只保存首选语言，不会自动下载语言包。还要在 **Installed language** 下方点 **`Download in <语言>`**（例如 **`Download in 繁體中文`**），等下载和校验完成，并确认 **Installed language** 已更新后再启动。单游戏选择会覆盖全局设置；只提供繁体的游戏在全局简体下会回退成英语，应给该游戏单独选 **繁體中文** 并下载语言包。**Game details → Compatibility → Windows language** 只设置 Wine 的代码页和字体，不等同于安装 Steam 语言包。

## 5. 仅续签、更新与迁移

**仅续签**：记录原版本、构建号、安装工具、签名团队和最早到期日及时区。保存退出，按机主要求核对键位。SideStore 先连接隧道，在 My Apps 刷新；AltStore 用原条目刷新；Sideloadly 沿用原账号和刷新功能；Xcode 沿用原团队、标识和签名工程。若只能强制升级、卸载或换团队，停止并说明。复核版本、构建号、键位未变，最早期限确实推后，应用能打开。免费签名通常约七天，按实际期限提前安排。看不到日期就写未验证。到此结束。

**原地更新**：先确认备份范围。机主明确不要全量复制时，按要求仅保存或比对指定配置。哈希不能恢复数据。核对 `madeira-library.json` 的目标游戏条目和游戏自己的按键文件。无双 4 Special 可在 `wine/drive_c/users/游戏用户/Documents/KOEI/Shin Sangokumusou 4 Special/` 查 `inputmap1.dat`、`inputmap2.dat`、`Savedata/save.dat`。保留现有输入模式，不要套用别人的键位。按第 2 节检查新版本，原工具、原团队、原标识覆盖。失败不卸载。更新后核对配置、期限、JIT 和读档。

**换机**：旧设备留到新机验收后。用目标机自己的签名和配对，重新导入游戏，仅恢复已核对的存档与配置。不要覆盖其他游戏、新进度或复用旧机配对文件。

## 6. 交付

先说能否使用和下一个必要动作。简述设备与版本、安装工具、签名期限、启动、配对、JIT、Memory+、输入和重启读档。每项按证据标通过、失败、受阻、未验证或不适用。出现问题只报告首个失败步骤和脱敏错误。不要把模拟测试、文件校验或另一款设备的结果当作本机通过。
