# Madeira 故障排查手册

[回到安装流程](../SKILL.md) · [无双手柄案例](dw4.md)

从最后一个成功的步骤往下查。每次只改一个变量，复测同一场景。看到旧游戏或存档消失时，先停下同步、重装和写入。

<a id="backup"></a>

## 备份、升级与恢复

以下为需要完整备份时的步骤。只续签、只核对键位或明确不做全量备份时，先看[更新分流](update.md)。

1. 游戏内保存并正常退出，等写入和云同步结束，再关 Madeira。记下游戏条目指向的目录、签名工具、团队和应用标识。截取控制器模式、图像设置和游戏内键位，隐去个人信息。
2. 用「文件」App 把可见的 Madeira 内容**复制**到电脑或外置盘的全新目录。仅存于该 App 内的副本会随卸载消失。优先保留游戏进度、配置、游戏库和自定义控制。检查 wine/drive_c/users 下各用户的 Documents、Saved Games、AppData，以及游戏目录。不同游戏位置不同，别只搜 save.dat。
3. 保存 madeira-library.json、madeira.cfg、madeira-controls.json 等存在的配置和完整游戏目录。空间足够时备份整个可访问的 Documents。文件共享看不到的内容要记录为缺口。配对文件、钥匙串和签名不保证可随文件恢复。
4. 核对文件数量、大小和关键存档的哈希。至少打开备份目录确认文件可读、时间与最后一次保存相符。复制中断或仅出现一个目录名不能作为成功证据。旧版本备份独立保留。
5. 优先同团队、同标识、原工具原地更新。若提示覆盖失败、需要删除或更换团队，先检查旧容器和可恢复性。不要直接卸载。重复图标可能是不同容器。
6. 恢复时先核对新旧路径和时间，逐文件恢复缺失项目。库文件仅合并目标条目，避免覆盖其他游戏。离线核对本地进度后再处理云同步冲突。重开游戏读档验证。

### Mac 上用 Xcode 只读提取

先运行 `xcrun devicectl list devices`，再用 `xcrun devicectl device info apps --device "$DEVICE"` 核对实际应用标识。下面的 DEVICE、BUNDLE、REMOTE 需按本机填写，REMOTE 是相对容器根目录的文件路径。示例只读游戏库，尚未备份存档。设备和 Xcode 版本不支持时用「文件」App。

```bash
set -eu
: "${DEVICE:?Set DEVICE}" "${BUNDLE:?Set BUNDLE}"
REMOTE='Documents/madeira-library.json'
OUT=$(mktemp -d "$HOME/Madeira-backup.XXXXXXXX")
xcrun devicectl device copy from --device "$DEVICE" \
  --domain-type appDataContainer --domain-identifier "$BUNDLE" \
  --source "$REMOTE" --destination "$OUT/library.json"
test -s "$OUT/library.json"
shasum -a 256 "$OUT/library.json"
```

复制前确认权限和磁盘空间。若遇到 socket 错误，单独复制普通文件并逐项核对。写入时禁止使用 `--remove-existing-content`，它可能清空目标目录。不要把整个 Documents 或 wine 当作单文件目的地。每次写完复制回新的本机路径，用 `cmp` 对比。

## 按症状查

| 现象 | 先检查 | 下一步与成功信号 |
|---|---|---|
| 电脑看不到 iPad | 数据线是否支持传输、解锁、信任电脑、设备驱动 | 先让 Finder 或 Apple Devices 看见目标，再查侧载工具 |
| 账号登录失败、-29004 | 记录报错在登录还是签名阶段，查时间、网络和工具服务 | 在可信网络重试原工具；保留旧 App。不要把账号或验证码交给 Agent |
| 无法验证 App、突然打不开 | 联网、开发者信任、开发者模式、签名到期日 | 用原工具刷新。同一团队与标识下核对主 App 和扩展最早到期日，确认期限确实延长，再重新打开 |
| 找不到 Pair with Madeira | 系统版本、Wi-Fi、本地网络权限、是否已在 App 发起配对 | 立即切到系统开发者模式页面；没有入口时走该设备的电脑配对文件路径 |
| Paired 但 JIT 红 | 当前 JIT 方式、LocalDevVPN 或 WireGuard 与 SideStore 后台服务、其他 VPN 是否互斥 | 按机主许可处理 VPN 冲突，重新 Check setup。映像下载失败先查网络、时间、空间和版本，再点 Enable JIT |
| Paired、LocalDevVPN 已连接，但 JIT 报无法访问本机或超时 `10.7.0.1:49152` | iPhone 是否真正关联到 Wi-Fi（设置里选中网络并出现 Wi-Fi 图标），还是仅蜂窝、仅打开 WLAN 未关联网络 | 若正在使用蜂窝数据，先实际加入任意 Wi-Fi 网络（不需要能上互联网），保持或重连 LocalDevVPN，再点 Check setup / Enable JIT。成功时日志有 `[jit-loopback] reachable ... 10.7.x` 和 `[OK] JIT enabled...`。无可用 Wi-Fi 见[离线 Wi-Fi 方案](#offline-wifi)；不要反复重装 |
| 一款游戏断网还能玩，换游戏或重启 Madeira 后要连 Wi-Fi | 先看 `[jit-on-play]` 是否在 Play 时自动启用 JIT、LocalDevVPN 是否仍连接，再看 Steam 离线登录是否就绪 | 从游戏库点 Play 会自动启用 JIT，没手动点 Enable JIT 不是判断依据。飞行模式下 LocalDevVPN 已连接时，新开 Madeira 也能自动启用；隧道未连接则先实际加入一个 Wi-Fi 网络（不需要互联网）。Steam 游戏另查游戏详情是否显示“Can be played offline”。复现时保留 `[jit-on-play]`、`[jit-loopback]`、`[dock-offline]` 与 `session-offline-*` 日志 |
| 找不到 helper 或 Memory+ 红 | 是否删了扩展、签名权限、版本、是否运行在容器工具内 | 核对开发签名和扩展。先备份，再考虑用原工具保留扩展重签。内存权限受限时先降低负载，记录未就绪项 |
| 启动黑屏或闪退 | 分清 App 打不开、游戏启动失败、片头后黑屏。查 JIT、Memory+、可用空间和本次日志 | 验证主程序和资源目录，先恢复该游戏默认设置。仅在明确报缺运行库时按游戏要求使用官方组件。降低分辨率后复测，记录第一次异常 |
| 导入后列表为空 | 是否已解压、复制完成，目录是否多嵌一层 | 游戏库点 + 重新选择正确 exe，核对相对路径。先别删除旧条目 |
| Steam 选了中文但启动仍是英语 | `Game language` 只保存偏好。查 `Installed language` 是否仍为旧语言，以及是否点过 `Download in <语言>`、下载是否完成 | 回到 **Game details → Steam** 点 `Download in <语言>`，确认 `Installed language` 更新后再启动。只提供繁体的游戏要在该游戏单独选繁體中文；例如 349040 在全局简体下会回退英语，已真机验证单独选繁體中文并下载语言包后生效。不要改 `appmanifest` 或游戏文件 |
| Steam 文字乱码或字体不对 | 区分 Steam 内容语言与 **Game details → Compatibility → Windows language** | 先按上一行装好内容语言包；Compatibility 的 Windows language 只改 Wine 代码页和字体，不会切换 Steam 语言内容 |
| 游戏正常但手柄无反应 | 蓝牙连接、启动前的输入模式、游戏 1P 副设定 | 先连手柄再重启游戏。尝试绑一个空格位，观察是 J1 还是键盘字母。切换模式后重新启动 |
| B 同时确认和返回 | 检查键盘映射里的 Enter、游戏原生映射、宏和连发 | 一次只启用一种输入方式，分别测菜单与战斗。全局交换 A/B 可能连战斗也换掉 |
| 退出后键位丢失 | 比较改键前、退出设置后、正常结束游戏后的文件时间和内容 | 从游戏自己的结束入口退出。文件不变查保存时机和路径；文件变了又失效查云覆盖、设备编号、启动模式和另一个容器 |
| 存档消失 | 检查应用标识、用户目录、游戏版本、云端冲突和最近写入时间 | 先复制新旧两份，找出最后有效进度。恢复一个副本到对应位置，用读档确认，禁止用空进度覆盖云端 |

<a id="offline-wifi"></a>

## 没有可用 Wi-Fi 时

**先分清三种状态：**

- **有蜂窝、未关联 Wi-Fi（含只开 WLAN 开关）**：LocalDevVPN 的 JIT 回环会失败，日志可见 `uses cell`、`Timed out connecting to 10.7.0.1:49152` 或 `Connection refused`。上游 [LocalDevVPN #31](https://github.com/jkcoxson/LocalDevVPN/issues/31) 记录这一限制；[Madeira JIT 指南](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md#localdevvpn-cellular-data-and-the-madeira-jit-shortcut) 也写明蜂窝数据占用网络时不可用。
- **已真正关联到 Wi-Fi**：不需要互联网；成功日志为 `[jit-loopback] reachable ... 10.7.x`，随后 `[OK] JIT enabled and debugger attached.`。LocalDevVPN 用户实际加入到任一 Wi-Fi 后即恢复。
- **飞行模式/完全无网络**：若 LocalDevVPN 已连接，回环仍可用；断网后重新打开 Madeira 也能在点 Play 时自动启用 JIT。2026-12-29 13:08 真机日志在无互联网（上传日志报 `NSURLErrorDomain -1009`）下依次出现 `[jit-on-play] JIT is not on: enabling it, then starting the game`、`[jit-loopback] reachable ... utun5 10.7.1.1`、`[OK] JIT enabled and debugger attached.`、`[OK] Debugger detached.` 与 `game shown (present)`。若 LocalDevVPN 尚未连接，飞行模式里无法新建隧道（上游 JIT 指南与 [LocalDevVPN #31](https://github.com/jkcoxson/LocalDevVPN/issues/31) 均有记录），此时需先实际加入 Wi-Fi 再连接。JIT 启用后可在本次 Madeira 进程内跨断网保留；Madeira 默认一进程只跑一个 Wine 会话，换游戏要上划重开，新进程会在 Play 时重新走启用流程。因此这不是“游戏无需 JIT 也能运行”。

**“没开 JIT 也能玩”的常见误会**：从游戏库点 Play 时，0.3.30 会先自动启用 JIT 再启动游戏，日志为 `[jit-on-play] JIT is not on: enabling it, then starting the game`；只有回环失败才会在游戏启动前中断。判断有没有用到 JIT 看 `[jit-loopback] reachable`、`[OK] JIT enabled...`、`[jit-on-play] JIT is on` 和 `[step] ... JIT on`，不要以是否手动点过 Enable JIT 为准。

让 iPhone 加入一个**不需要互联网的普通 Wi-Fi 热点**，可给系统一个真实 AP：

- 随身/旅行路由器：不接外网，仅供电并开启 Wi-Fi，让 iPhone 连接它的 SSID。
- 另一部手机开 Personal Hotspot，或蜂窝版 iPad 开热点；目标 iPhone 只是借这个 Wi-Fi 关联，不要求热点真的能上外网，但发射端本身要具备热点能力。
- Mac/PC 用 Internet Sharing 创建普通 Wi-Fi 热点；需要独立的上游接口（例如 USB 或有线网）。只用同一块 Wi-Fi 上网的 Mac 不能同时用该网卡发射热点。没有上游时，网上有把 `lo0` 注册为网络服务的技巧，但会改系统网络服务，未在本机验证，不作为首选。

这不是在 iPhone 上伪造 Wi-Fi，而是提供一个真实 AP 让系统关联。此类离线热点按原理可行，但尚未在参考 iPhone 上实测；连接后按正常流程重连 LocalDevVPN，再点 Check setup / Enable JIT。普通未越狱 App 只能用 `NEHotspotConfigurationManager` 加入已有网络，没有公共 API 创建系统 Wi-Fi 接口或热点供本机加入，同一部 iPhone 也不能加入自己的 Personal Hotspot。不要安装来路不明的“假 Wi-Fi”应用或改系统文件。WireGuard 同样要求 Wi-Fi，换 VPN 不能绕过。

Steam 游戏的离线启动是另一层条件：Steam 必须在一次联网启动中保存离线登录并确认许可，游戏详情应显示“Can be played offline”。否则即使 JIT 已启用，也可能必须连 Wi-Fi 让 Steam 完成登录。2026-12-29 12:26、12:59 真机《NARUTO SHIPPUDEN: Ultimate Ninja STORM 4》的联网启动日志均有 `[dock-offline] enabled=1 network=up request=0 account-saved=1 game-started-online=1`，随后出现 `session-offline-logon-result=1`、`session-offline-entitled=1`、`session-offline-listed=1` 与 `game shown (game-window)`；该轮更早一次 12:24 的启动没有留下应用日志，只留有运行记录，无法判定当时卡在 JIT 还是 Steam Dock。遇到“一个游戏能离线、另一个要联网”，把 JIT 回环日志和 `[dock-offline]` / `session-offline-*` 分开看。

续签和 JIT 是两件事。临行前用原签名工具验证一次刷新，并实际断开电脑冷启动。内置续签的可用性和登录方式随版本变化，参见[上游说明](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md#refreshing-the-signing)。不要把开启自动刷新视作续签成功。

<a id="report"></a>

## 可复制的求助模板

```text
设备型号 / 系统版本 / 剩余空间
Madeira 版本与 build / 安装工具 / 是否刚升级
游戏名称、版本 / 导入方式 / 主程序文件名
配对方式 / VPN / JIT / Memory+ 各项状态
手柄型号 / 启动前输入模式 / 游戏中识别的键位
最后成功的一步 / 最短复现步骤 / 预期和实际结果
发生时间和时区 / 第一条相关错误及前后几行
已试过的单项改动 / 结果 / 备份是否可读
```

只分享脱敏后的必要片段。删掉账号、设备标识、令牌、证书、配对信息和私人路径。

## Mac 开发签名备用路线

适用于侧载工具持续登录失败、机主已具备 Xcode 签名经验的情况。先在 Xcode → Settings → Accounts 登录机主账号，选择个人团队，连接并信任目标设备。在临时工程用自动签名验证该团队能为此设备申请开发描述文件。不要把其他人的签名工程直接装到自己的设备。

案例版本需要主应用、JITHelper、MemoryHost 各自匹配的标识和描述文件。先解包目标 IPA，核对实际扩展与权限。主应用和每个扩展都要匹配团队、设备、标识及有效期。可用以下命令在本机检查单个组件，变量 TARGET 指向 .app 或 .appex。输出含私人信息，不要贴到公共对话。

```bash
codesign -d --entitlements :- "$TARGET"
security cms -D -i "$TARGET/embedded.mobileprovision" | plutil -p -
```

检查主应用是否允许调试（get-task-allow）。更改标识时也要检查扩展前缀、后台配对任务标识和 URL 配置。不能靠手动声明获得描述文件未批准的权限。由具备权限的签名工具先处理嵌套框架和扩展，最后签主应用。用 `codesign --verify --deep --strict "$APP"` 检查签名结构，再通过 Xcode → Devices and Simulators 选择目标设备与已签名的 .app 安装。已有数据按机主要求确认备份与覆盖范围。安装后仍按主指南逐项检查信任、JIT、Memory+、冷启动和存档。
