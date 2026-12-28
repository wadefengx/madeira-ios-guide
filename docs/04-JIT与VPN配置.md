# 04　让 Madeira 能运行游戏

> Release 中的 LocalDevVPN 1.3.0 标有 `DO-NOT-INSTALL`，主程序和 VPN 扩展均未通过验签。仅供归档，不要安装、重签或授予 VPN 权限。

> 先做[系统检查](00-设备兼容性检查.md)。18.x 改走[外部 StikDebug 实验路线](10-iOS18旧系统适配.md)，17.x 及以下停止安装 0.3.30。以下常规步骤适用于 26 / 27，勿自动升级系统。

[目录](../README.md) · [官方 JIT 说明](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md) · [WireGuard 带图教程](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/16-jit-with-wireguard.md)

JIT 用来执行游戏代码。每次彻底退出后可能都要重新启用。先核对三件事。

## 1. 配对本机

在 Madeira 的 Settings → JIT 选择 Built-in StikJIT。Automatic 在安装 StikDebug 时可能选用它。

- 系统 27 及以上且提供应用内配对时，打开 Wi-Fi，允许本地网络。点 JIT setup → Pair in Madeira，切到系统「设置 → 隐私与安全性 → 开发者模式 → Pair with Madeira」，按提示输入通知里的代码。返回确认 Paired。
- 系统 26 或没有入口时，用可信电脑按[配对文件指南](https://github.com/StikDebug/StikDebug-Guide/blob/main/pairing_file.md) 为本机生成文件，进入 JIT setup → Import pairing file。文件仅属于此设备，勿发给 Agent。若选外部 StikDebug，把文件导入 StikDebug。

## 2. 建立本机连接

已装 LocalDevVPN 的可直接连接。上游记录该应用已下架。新设备使用 Wi-Fi 和 [SideStore 0.7.0+](01-安装前准备.md)： 若已按 01 配好并确认自刷新，只需保持隧道和 SideStore 后台运行，直接到第 3 步。以下用于尚未导入配置的已有 SideStore 用户，不要重复导入。

1. 安装 [WireGuard](https://apps.apple.com/us/app/wireguard/id1441195209)。在 SideStore → Settings → User Customizations 点 Export WireGuard Config，分享到 WireGuard，由本人允许 VPN。
2. 同页开启 EMProxy (WireGuard) Server，点 Restart Now，重新打开 SideStore，留在后台。
3. 在 WireGuard 打开 SideStore 隧道。失败时先查 Wi-Fi 和其他 VPN 冲突，再到 SideStore → Settings → Developer Options → Start EMProxy。不要擅自停用公司 VPN。

## 3. 验证

回到 Madeira，内置路线点 Check setup，等匹配的开发者磁盘映像就绪。点 Enable JIT。外部路线也从 Madeira 发起。JIT 变绿后可[导入游戏](05-游戏安装与导入.md)。Memory+ 单独记录，关闭时部分大游戏可能受限。失败查 [08](08-常见问题.md)。
