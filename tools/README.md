# 可选辅助工具

[English](../en/tools/README.md)

[返回首页](../README.md#简体中文)。可完全跳过，直接按平台教程安装。这些工具不收集账号、不代签、不上传设备数据、不复制游戏库。下载会访问 GitHub。操作后再打开菜单可执行下一项。

需要 [Python 3](https://www.python.org/downloads/)（建议 3.12）。Mac 双击 mac/Madeira.command，Windows 安装带 py 启动器的 Python 后双击 windows/Madeira.cmd。若被系统拦截，先核对来源和脚本内容，不关闭系统防护。也可在 tools 目录打开终端按下表运行。Windows 将 python3 换成 py -3。

| 菜单 | 命令 | 用途 |
| --- | --- | --- |
| 1 | `python3 madeira.py env` | 看电脑系统、Python、磁盘和 USB 模块，不验证驱动或账号 |
| 2 | `python3 madeira.py usb` | 可选。仅接一台已信任、解锁的设备，读型号、系统、Madeira 版本和同标识描述文件日期 |
| 3 | `python3 madeira.py download` | 取 GitHub 最新正式版并比对 SHA-256。默认写入用户目录 Downloads/Madeira，可在命令后追加一个带引号的目录。已有不同文件不会覆盖。推荐本机 APFS 或 NTFS，需支持硬链接 |
| 4 | `python3 madeira.py compare "更新前文件" "更新后文件"` | 比较两份本地文件。无双先比 inputmap1.dat、inputmap2.dat，再查游戏库中对应条目。库有其他变更时请人工核对。不会创建备份或恢复数据 |
| 5 | `python3 -B compatibility.py iPhone14,5 18.6` | 离线分流。输入 ProductType 或完整英文机型名，系统版本单独填。菜单 2 也调用这一检查 |
| 6 | `python3 -B madeira.py baseline` | 固定下载官方 0.3.30，核对发布摘要和本包内置 SHA-256。仅下载，不安装。18.x 机主确认实验后才用，不要选 3 |

**检查本地安装包**　在 tools 目录执行 `python3 -B compatibility.py iPad7,11 18.7 --ipa "实际路径/Madeira-0.3.30.ipa"`。PowerShell 将 python3 改为 py -3。仅在本地读取 Info.plist，不安装、不提取到磁盘。多组件要求不同，详见 [18.x 说明](../docs/10-iOS18旧系统适配.md)。输出是人工决策参考，脚本正常结束只表示完成读取，不代表允许安装。

[离线设备表](device-database.json) 来自 [AppleDB](https://api.appledb.dev/device/main.json) 机型信息摘录。优先使用 USB 获取的产品标识。RAM 仅列有明确记录的机型。陌生型号、版本变化或数据不一致时保留现状。菜单 3 独立下载最新稳定版，不会自动挑选旧版。

## 仅菜单 2 需要额外安装

先取得机主同意，在自己电脑创建新虚拟环境。若该目录已存在，先核对来源，勿覆盖。确保系统能在 Finder 或 Apple 设备管理软件中识别设备。以下命令从 PyPI 安装第三方依赖，失败可直接改用原工具查看有效期。

macOS 终端

    python3.12 -m venv "$HOME/.madeira-usb"
    "$HOME/.madeira-usb/bin/python" -m pip install pymobiledevice3==11.83.0
    "$HOME/.madeira-usb/bin/python" -B madeira.py usb

Windows PowerShell

    py -3.12 -m venv "$HOME\.madeira-usb"
    & "$HOME\.madeira-usb\Scripts\python.exe" -m pip install pymobiledevice3==11.83.0
    & "$HOME\.madeira-usb\Scripts\python.exe" -B madeira.py usb

双击菜单会优先使用上述环境。命令行须从 tools 目录运行。USB 只显示同标识描述文件中最晚日期，未验证开发证书匹配、撤销状态或实际生效的描述文件。缺失、重复、通配符或重签改名时，以原安装工具为准。续签要核对各必需组件并实际重开应用。输出不要原样公开。

## 限制

Windows 批处理和两平台 USB 路线需要目标机复核。出现网络、磁盘、证书或签名错误时停止，不关闭 TLS 校验。按 [Mac](../docs/02-Mac安装教程.md) 或 [Windows](../docs/03-Windows安装教程.md) 由原工具完成安装、刷新及更新。
