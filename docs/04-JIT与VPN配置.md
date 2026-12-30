# 04　让 Madeira 能运行游戏

> Release 中的 LocalDevVPN 1.3.0 标有 `DO-NOT-INSTALL`，主程序和 VPN 扩展均未通过验签。仅供归档，不要安装、重签或授予 VPN 权限。

> 先做[系统检查](00-设备兼容性检查.md)。18.x 改走[外部 StikDebug 实验路线](10-iOS18旧系统适配.md)，17.x 及以下停止安装 0.3.30。以下常规步骤适用于 26 / 27，勿自动升级系统。

[目录](../README.md#简体中文) · [官方 JIT 说明](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md) · [WireGuard 带图教程](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/16-jit-with-wireguard.md)

JIT 用来执行游戏代码。每次彻底退出后可能都要重新启用。先核对三件事。

## 1. 配对本机

在 Madeira 的 Settings → JIT 选择 Built-in StikJIT。Automatic 在安装 StikDebug 时可能选用它。

- 系统 27 及以上且提供应用内配对时，打开 Wi-Fi，允许本地网络。点 JIT setup → Pair in Madeira，切到系统「设置 → 隐私与安全性 → 开发者模式 → Pair with Madeira」，按提示输入通知里的代码。返回确认 Paired。
- 系统 26 或没有入口时，用可信电脑按[配对文件指南](https://github.com/StikDebug/StikDebug-Guide/blob/main/pairing_file.md) 为本机生成文件，进入 JIT setup → Import pairing file。文件仅属于此设备，勿发给 Agent。若选外部 StikDebug，把文件导入 StikDebug。

## 2. 建立本机连接

先确认手机正在使用哪种网络：

- **仅蜂窝，或只打开 WLAN 但没有加入任何网络**：LocalDevVPN 的 JIT 回环会失败，日志可见 `uses cell`、连接 `10.7.0.1:49152` 超时或拒绝。先让手机实际加入一个 Wi-Fi 网络；Wi-Fi 不需要能访问互联网。[LocalDevVPN #31](https://github.com/jkcoxson/LocalDevVPN/issues/31) 与[上游 JIT 说明](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md#localdevvpn-cellular-data-and-the-madeira-jit-shortcut)记录了蜂窝限制。
- **飞行模式或完全无网络**：若 LocalDevVPN 已连接，回环仍可用；断网后重新打开 Madeira 也能在点 Play 时自动启用 JIT。若隧道尚未连接，飞行模式里无法新建，需要先退出飞行模式并实际加入一个 Wi-Fi 网络（或先连上隧道再断网；上游还提到可短暂开蜂窝让 LocalDevVPN 连上后关蜂窝，列为未验证做法）。Madeira 默认一进程只跑一个 Wine 会话，换游戏要上划重开并重新走一遍 JIT 启用。详见[故障表](../skills/madeira-ipad/references/troubleshooting.md#offline-wifi)。
- **没有可用 Wi-Fi**：可用不接外网的旅行路由器、另一部手机热点或具备独立上游的电脑 Internet Sharing 提供真实 Wi-Fi 关联，见[离线热点方案](../skills/madeira-ipad/references/troubleshooting.md#offline-wifi)。普通未越狱 App 不能在本机伪造 Wi-Fi 接口。

**从游戏库点 Play 会自动启用 JIT**：日志会先出现 `[jit-on-play] JIT is not on: enabling it, then starting the game`，随后 `[jit-loopback] reachable ...` 与 `[OK] JIT enabled...`；没手动点 Enable JIT 不等于游戏在无 JIT 下运行。

已装 LocalDevVPN 的可直接连接。上游记录该应用已下架。新设备使用 Wi-Fi 和 [SideStore 0.7.0+](01-安装前准备.md)： 若已按 01 配好并确认自刷新，只需保持隧道和 SideStore 后台运行，直接到第 3 步。以下用于尚未导入配置的已有 SideStore 用户，不要重复导入。

1. 安装 [WireGuard](https://apps.apple.com/us/app/wireguard/id1441195209)。在 SideStore → Settings → User Customizations 点 Export WireGuard Config，分享到 WireGuard，由本人允许 VPN。
2. 同页开启 EMProxy (WireGuard) Server，点 Restart Now，重新打开 SideStore，留在后台。
3. 在 WireGuard 打开 SideStore 隧道。失败时先查 Wi-Fi 和其他 VPN 冲突，再到 SideStore → Settings → Developer Options → Start EMProxy。不要擅自停用公司 VPN。

## 3. 验证

回到 Madeira，内置路线点 Check setup，等匹配的开发者磁盘映像就绪。点 Enable JIT。外部路线也从 Madeira 发起。JIT 变绿后可[导入游戏](05-游戏安装与导入.md)。Memory+ 单独记录，关闭时部分大游戏可能受限。下次冷启动若 JIT 失效，先确认网络条件并重新启用 JIT；从游戏库点 Play 时 Madeira 会自动先启用 JIT。Steam 游戏的离线登录要单独准备。失败查 [08](08-常见问题.md)。
