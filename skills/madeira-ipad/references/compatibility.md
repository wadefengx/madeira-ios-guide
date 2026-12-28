# 保留原系统的兼容性检查

先问机主的目标是保留现有版本、仅续签、试装还是迁移。读取「设置 → 通用 → 关于本机」的机型名称和系统完整版本，核对 Madeira 版本、构建号与安装来源。不要收集序列号、UDID、账号或配对文件。没有明确授权不安装、不更改系统。旧版能用时优先维持原环境，**不以升级系统、还原或卸载作为排障步骤**。 仅续签时直接看[同版本刷新](update.md)，不执行下面的试装和配对。

## 先分流，再操作

以下按 [Madeira 0.3.30 官方说明](https://github.com/willfaust/Madeira/tree/v0.3.30#install) 与该版 IPA。系统指 iOS 或 iPadOS。换版本先查对应标签及实际包。

| 系统 | 结论与动作 |
| --- | --- |
| 17.x 及更早 | 0.3.30 主程序最低 18.0。停止这版安装，保留现有应用。外部调试器支持 17.4 也不能改变主程序门槛 |
| 18.x | 官方安装指南范围外。只在机主接受实验并能保留原数据时尝试下面的外部路线。若只问是否兼容，到此只读回答 |
| 26.x | 满足公开系统要求。内置 JIT 用本设备的配对文件 |
| 27.x | 满足公开系统要求。有应用内配对入口时优先使用，缺失时用本机配对文件 |
| 其他、未知或型号与系统矛盾 | 保留现状，核对输入、对应版本与厂商支持范围。在确认前不继续安装 |

## 18.x 实验步骤

1. **先查现状。** 记录当前版本、签名期限、游戏目录和存档状态。已有可用安装只做所需的检查或同版本续签。不能确认能保留数据时停止覆盖。新机先检查签名工具、VPN 和外部调试器是否支持该小版本以及免费签名剩余名额，勿为腾名额删除其他应用。
2. **核对安装包。** 使用[官方发行版](https://github.com/willfaust/Madeira/releases/tag/v0.3.30)的 Madeira-0.3.30.ipa 并核对 SHA-256。不要用自动取最新版的入口。SideStore 的 My Apps 点 + 选择已核对的本地文件，或用 Sideloadly 拖入该文件。不能固定版本就停止。主程序最低 18.0，JITHelper 最低 26.0。保留开发签名的调试权限。按原工具安装，若签名工具或系统因某个扩展拒绝，记录组件名、原始错误码和步骤并停下。不要改最低版本字段或批量移除扩展。若已装，直接测试能否打开游戏库。
3. **外部配对。** 在 [StikDebug 官方仓库](https://github.com/StikDebug/StikDebug)确认其当前获取方式及系统要求。按[配对说明](https://github.com/StikDebug/StikDebug/blob/main/PAIRING.md)用可信电脑上的 iloader 为本机生成配对文件，私下传给该设备并导入 StikDebug。不要导入别人的记录，也不要在 18 上找系统 27 的 Pair with Madeira。
4. **连接并启用。** 连 Wi-Fi。有 LocalDevVPN 的先用原连接。否则按 [Madeira 的 WireGuard 指南](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/16-jit-with-wireguard.md) 配好 SideStore 0.7.0+ 和 EMProxy，保持 SideStore 在后台。检查 StikDebug 实际版本要求的回环连接和开发者磁盘映像已经就绪，不要同时开多个 VPN。打开 Madeira → Settings → JIT，明确选择 **StikDebug**，从 **Madeira** 点 Enable JIT 并回到应用。不要只在 StikDebug 列表中点启动。未看到 JIT 开启就停在这里。
5. **验证轻量游戏。** 先看 Memory+，记录 On 或 Off，再用自己的小型游戏验证标题、画面、声音、输入、保存和重启读档。断开电脑重新冷启动，再判定是否能独立使用。失败时先分辨是安装拒绝、启动即退、JIT 未附加、图形初始化失败还是内存压力。首次试跑不要覆盖旧档。

依据为 [Madeira 内置检查](https://github.com/willfaust/Madeira/blob/v0.3.30/app/Madeira/JITBuiltInHost.swift#L53-L55)、[18.x 排障提示](https://github.com/willfaust/Madeira/blob/v0.3.30/app/Madeira/JITSetup.swift#L1023-L1045)和 [JIT 协议说明](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md)。StikDebug 自身支持 18.x，未验证这套组合在 18.x 完整运行。报告必须标明最后一个通过的步骤。
