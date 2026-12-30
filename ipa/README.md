# IPA 文件说明 · 2026-12-28

[English](../en/ipa/README.md)

> 从[本仓库 Release](https://github.com/wadefengx/madeira-ios-guide/releases/tag/madeira-0.3.30) 或下表官方发布页下载。源码 ZIP 不含 IPA。下载后请核对 [SHA256SUMS](SHA256SUMS)。

先读[设备兼容性检查](../docs/00-设备兼容性检查.md)。只续签时用原安装工具，不要为了续签换版本。下载好的 IPA 仍需机主的安装工具完成签名。

| 文件 | 来源与检查 | 用途 |
| --- | --- | --- |
| [Madeira-0.3.30.ipa](https://github.com/wadefengx/madeira-ios-guide/releases/download/madeira-0.3.30/Madeira-0.3.30.ipa) | [官方 0.3.30](https://github.com/willfaust/Madeira/releases/tag/v0.3.30)，build 330，SHA-256 与 GitHub 一致 | 主程序。官方要求系统 26 以上，18.x 见[实验指南](../docs/10-iOS18旧系统适配.md) |
| [StikDebug-3.4.0.ipa](https://github.com/wadefengx/madeira-ios-guide/releases/download/madeira-0.3.30/StikDebug-3.4.0.ipa) | [官方 3.4.0](https://github.com/StikDebug/StikDebug/releases/tag/3.4.0)，SHA-256 与 GitHub 一致 | 仅外部 JIT 方案需要。最低系统声明 17.4，不能由此推断 Madeira 支持 17.4 |

两份官方文件的主程序均未预签名。可用 SideStore 的 My Apps → + 选择对应本地 IPA，或在电脑签名工具中选择文件。不要重复安装。手动选包仍需联网完成账号验证、配对等步骤。以后要最新版本请重新核对发布页。

## LocalDevVPN 1.3.0 仅供归档

Release 中的 LocalDevVPN 1.3.0 标有 `DO-NOT-INSTALL`，主程序和 VPN 扩展均未通过验签。仅供归档，不要安装、重签或授予 VPN 权限。

[查看 Release 归档说明](https://github.com/wadefengx/madeira-ios-guide/releases/tag/madeira-0.3.30)。用户提供的文件仅在附件名增加警示前缀，内容未改动。以下摘要仅用于辨识该副本，不能证明来源或安全性，因此未加入上面两个官方包的校验清单。

- 文件名 `DO-NOT-INSTALL-com.jkcoxson.LocalDevVPN_1.3.0_und3fined.ipa`
- SHA-256 `812245542a367730c16ebb179fe1b6fb477a13d37e78d6645f084025cb4a4571`

[作者说明](https://github.com/jkcoxson/LocalDevVPN#download)指出，以前下载过的用户可从 App Store 已购项目重新获取。自行构建或侧载需要具备 VPN 权限的付费开发者账号。免费账号可按[准备指南](../docs/01-安装前准备.md)配置 SideStore + WireGuard。

## 核对文件

将下载的文件放到本地 ipa 目录。两个文件都已下载时，在该目录运行 `shasum -a 256 -c SHA256SUMS`。只下载一个时用 `shasum -a 256 *.ipa`。Windows 用 `Get-FileHash -Algorithm SHA256 -Path .\*.ipa`。与清单及官方发布值不符时停止。
