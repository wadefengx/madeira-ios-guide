# 02　Mac 安装

> 先做[系统检查](00-设备兼容性检查.md)。18.x 改走[外部 StikDebug 实验路线](10-iOS18旧系统适配.md)，17.x 及以下停止安装 0.3.30。以下常规步骤适用于 26 / 27，勿自动升级系统。

[准备与选路线](01-安装前准备.md) · [官方图示](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/01-install-madeira.md)

## 新手推荐

没有 LocalDevVPN 时，在 [官方准备页](https://docs.sidestore.io/docs/installation/prerequisites) 选 macOS，安装 iloader。按 [01 的路线选择](01-安装前准备.md) 依次导入 WireGuard 配置、安装 SideStore、开启隧道和 EMProxy、验证 SideStore 自刷新，再通过 Sources 安装 Madeira。随后按 [04](04-JIT与VPN配置.md) 配对和启用 JIT。

## 已有 VPN 时直接安装 IPA

1. 从 [Sideloadly 官网](https://sideloadly.io/) 下载 macOS 版本并按提示安装。连接设备，保持解锁，在 Finder 确认设备名。
2. 从[官方发行页](https://github.com/willfaust/Madeira/releases/latest) 的 Assets 下载对应 Madeira-版本.ipa，勿选源码 ZIP。可双击 [Mac 辅助菜单](../tools/mac/Madeira.command) 选 3 自动校验下载。手动验证时在终端输入 `shasum -a 256 `，拖入文件并回车，对照同版 SHA-256。
3. 打开 Sideloadly，确认 iDevice 为自己的设备，拖入 IPA，选择开发签名，填自己的 Apple 账号，点 Start。密码与双重验证由本人处理。若询问扩展，保留 JITHelper 和 MemoryHost。无法判断时先停止并看 [08](08-常见问题.md)。
4. 完成后核对桌面图标，执行 [01 首次打开](01-安装前准备.md) 并进入 [04](04-JIT与VPN配置.md)。若连不上开发者服务，保留错误码，不反复提交密码。

## 已有 Xcode 开发环境

在 Xcode → Settings → Accounts 核对团队，Window → Devices and Simulators 检查设备。仅有原始 IPA 时优先使用前述安装工具。已有自己的工程和签名材料者参考[签名核对表](../skills/madeira-ipad/references/update.md)及[开发签名排障](../skills/madeira-ipad/references/troubleshooting.md)。安装到目标设备的是经过自身团队签名校验的 .app。不可用他人的证书、配对文件或硬编码标识。
