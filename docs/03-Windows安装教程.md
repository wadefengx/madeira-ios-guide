# 03　Windows 安装

> 先做[系统检查](00-设备兼容性检查.md)。18.x 改走[外部 StikDebug 实验路线](10-iOS18旧系统适配.md)，17.x 及以下停止安装 0.3.30。以下常规步骤适用于 26 / 27，勿自动升级系统。

[准备与选路线](01-安装前准备.md) · [官方图示](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/01-install-madeira.md)

## 新设备

按 [官方准备页](https://docs.sidestore.io/docs/installation/prerequisites) 选择 Windows。先核对系统类型，当前 iloader 路线不支持 32 位 Windows 和 Windows 10 ARM。按该页安装 iTunes 和 iloader，推荐 MSI。下方 Sideloadly 的驱动要求仅适用于直装路线。

按 [01 的路线选择](01-安装前准备.md) 依次导入 WireGuard 配置、接线安装 SideStore、开启隧道和 EMProxy、重开 SideStore。先在 My Apps 验证 SideStore 自刷新，成功后再用 Sources 安装 Madeira。进入 [04](04-JIT与VPN配置.md) 配对并开启 JIT。

## 通过 Sideloadly 安装 IPA

1. 在 [Sideloadly 官网](https://sideloadly.io/) 点 Windows，选择匹配的系统位数。该工具要求网页版 iTunes 和 iCloud。按下载弹窗中的 Apple 链接准备。已装 Microsoft Store 版时先评估现有同步、备份及账号影响，不要让 Agent 自动卸载软件。其他路线按其各自要求准备驱动。
2. 连接并解锁，在设备上点信任。在 Sideloadly 的 iDevice 列表中确认设备。看不到时先检查线材、驱动与信任。
3. 从[官方发行页](https://github.com/willfaust/Madeira/releases/latest) 取 .ipa。可双击 [Windows 辅助菜单](../tools/windows/Madeira.cmd) 选 3。手动验证在 PowerShell 运行 `Get-FileHash -LiteralPath "实际文件路径" -Algorithm SHA256`，对照该版本摘要。
4. 将 IPA 拖进 Sideloadly，使用机主的 Apple 账号和开发签名，点 Start，本人完成验证。保留 JITHelper 和 MemoryHost。若要求移除全部扩展，先看 [08](08-常见问题.md)。
5. 确认出现图标，执行 [01 首次打开](01-安装前准备.md) 和 [04](04-JIT与VPN配置.md)。记下原工具，下一次仍用它续签。Windows 辅助菜单不负责签发证书。
