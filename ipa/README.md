# IPA 文件说明 · 2026-12-28

> 本仓库不含 IPA 文件（GitHub 单文件上限 100MB）。请从下表的官方发布页下载，并用 [SHA256SUMS](SHA256SUMS) 核对。LocalDevVPN 副本签名无效，未收录。

先读[设备兼容性检查](../docs/00-设备兼容性检查.md)。只续签时用原安装工具，不要为了续签换版本。下载好的 IPA 仍需机主的安装工具完成签名。

| 文件 | 来源与检查 | 用途 |
| --- | --- | --- |
| [Madeira-0.3.30.ipa](Madeira-0.3.30.ipa) | [官方 0.3.30](https://github.com/willfaust/Madeira/releases/tag/v0.3.30)，build 330，SHA-256 与 GitHub 一致 | 主程序。官方要求系统 26 以上，18.x 见[实验指南](../docs/10-iOS18旧系统适配.md) |
| [StikDebug-3.4.0.ipa](StikDebug-3.4.0.ipa) | [官方 3.4.0](https://github.com/StikDebug/StikDebug/releases/tag/3.4.0)，SHA-256 与 GitHub 一致 | 仅外部 JIT 方案需要。最低系统声明 17.4，不能由此推断 Madeira 支持 17.4 |

两份官方文件的主程序均未预签名。可用 SideStore 的 My Apps → + 选择对应本地 IPA，或在电脑签名工具中选择文件。不要重复安装。手动选包仍需联网完成账号验证、配对等步骤。以后要最新版本请重新核对发布页。

## LocalDevVPN 副本仅供辨识，不要安装或分发

目录「签名无效-勿安装」中的 LocalDevVPN 1.3.0 build 1 来自用户提供的文件。主程序和 TunnelProv.appex 都未通过 codesign 严格签名校验，无法确认原始来源或修改内容。不要重签、安装或授予 VPN 权限。对外分享时排除此目录。其摘要只标识收到的副本。

[作者说明](https://github.com/jkcoxson/LocalDevVPN#download)指出，以前下载过的用户可从 App Store 已购项目重新获取。自行构建或侧载需要具备 VPN 权限的付费开发者账号。免费账号可按[准备指南](../docs/01-安装前准备.md)配置 SideStore + WireGuard。

## 核对文件

完整目录在 Mac 终端进入 ipa 后运行 `shasum -a 256 -c SHA256SUMS`。只分享两个官方文件时，使用 `shasum -a 256 *.ipa` 对照清单前两行。Windows PowerShell 用 `Get-FileHash -Algorithm SHA256 -Path .\*.ipa`。与[摘要清单](SHA256SUMS)和官方发布值不一致时停止。哈希一致只表示文件内容相同。
