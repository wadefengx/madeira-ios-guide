"""Local, read-only device checks and verified Madeira downloads."""
import argparse
import asyncio
import hashlib
import json
import os
import platform
import re
import shutil
import sys
import tempfile
import urllib.request
from datetime import timezone
from pathlib import Path

from compatibility import BASELINE, report


class DeviceCheckError(Exception):
    """User-facing USB checks without device identifiers."""


REPO = "willfaust/Madeira"
API = f"https://api.github.com/repos/{REPO}/releases/latest"
PINNED_API = f"https://api.github.com/repos/{REPO}/releases/tags/v{BASELINE[0]}"
PINNED_SHA256 = "258c344a07540876ceccacab9577ada3f82739b8e383059bbbd1f55d8dc68466"


def fingerprint(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def asset(data):
    tag = data["tag_name"]
    if data["draft"] or data["prerelease"] or not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
        raise ValueError("不是受支持的稳定版，请人工核对。")
    filename = f"Madeira-{tag[1:]}.ipa"
    url = f"https://github.com/{REPO}/releases/download/{tag}/{filename}"
    matches = [item for item in data["assets"] if item["name"] == filename and item["browser_download_url"] == url]
    if len(matches) != 1 or not re.fullmatch(r"sha256:[a-f0-9]{64}", matches[0].get("digest") or ""):
        raise ValueError("未找到唯一官方 IPA 和 SHA-256，已停止。")
    return filename, url, matches[0]["digest"][7:]


def request(url):
    response = urllib.request.urlopen(url, timeout=60)
    if not response.geturl().startswith("https://"):
        response.close()
        raise ValueError("非 HTTPS 地址。")
    return response


def download(folder, pinned=False):
    with request(PINNED_API if pinned else API) as response:
        name, url, expected = asset(json.load(response))
    if pinned and (name != f"Madeira-{BASELINE[0]}.ipa" or expected != PINNED_SHA256):
        raise ValueError("发布版本或摘要与 0.3.30 研究基线不一致，已停止。")
    print(name, expected, flush=True)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / name
    if target.is_symlink() or (target.exists() and fingerprint(target) != expected):
        raise ValueError("目标冲突，未覆盖。请换目录。")
    if not target.exists():
        with tempfile.TemporaryDirectory(dir=folder) as staging:
            candidate = Path(staging) / name
            with request(url) as response, candidate.open("xb") as output:
                shutil.copyfileobj(response, output, 1024 * 1024)
            if fingerprint(candidate) != expected:
                raise ValueError("摘要不匹配，已丢弃本次下载。")
            os.link(candidate, target)
    print("SHA-256 一致，未安装。", target)


def environment():
    print(platform.system(), platform.release(), "Python", platform.python_version())
    print("用户目录剩余 GiB", shutil.disk_usage(Path.home()).free // 1024**3)
    if sys.platform == "darwin":
        print("xcrun 路径", shutil.which("xcrun") or "未发现，普通直装不要求 Xcode")
    elif sys.platform == "win32":
        print("Sideloadly 用户请在已安装应用中核对网页版 iTunes、iCloud。")
    from importlib.util import find_spec
    print("可选 USB 模块", "已发现" if find_spec("pymobiledevice3") else "未安装，见 tools/README.md")


def summarize(apps, profiles):
    candidates = [app for app in apps.values() if app.get("CFBundleDisplayName") == "Madeira"
                  or app.get("CFBundleName") == "Madeira"]
    if len(candidates) != 1:
        raise DeviceCheckError("无法唯一识别 Madeira，改用原安装工具检查。")
    app = candidates[0]
    print("Madeira", app.get("CFBundleShortVersionString"), app.get("CFBundleVersion"))
    identity = app.get("Entitlements", {}).get("application-identifier")
    if not identity:
        raise DeviceCheckError("无法读取签名标识，期限未验证。")
    for suffix in ("", ".JITHelper", ".MemoryHost", ".Tunnel"):
        expiries = [profile["ExpirationDate"] for profile in profiles
                    if profile.get("Entitlements", {}).get("application-identifier") == identity + suffix]
        if not expiries and suffix == ".Tunnel":
            continue
        stamp = "未找到精确匹配"
        if expiries:
            latest = max(expiries)
            if latest.tzinfo is None:
                latest = latest.replace(tzinfo=timezone.utc)
            stamp = latest.astimezone().isoformat()
        print(suffix or "主程序", stamp)
    print("仅显示同标识描述文件最晚日期，不证明实际签名、扩展或续签有效。")


async def usb():
    from pymobiledevice3.lockdown import create_using_usbmux
    from pymobiledevice3.services.installation_proxy import InstallationProxyService
    from pymobiledevice3.services.misagent import MisagentService
    from pymobiledevice3.usbmux import list_devices

    devices = [device for device in await list_devices() if device.is_usb]
    if len(devices) != 1:
        raise DeviceCheckError(f"发现 {len(devices)} 台 USB 设备，请只连接一台已信任的目标设备。")
    async with await create_using_usbmux(serial=devices[0].serial, connection_type="USB", autopair=False) as lockdown:
        model = lockdown.all_values.get("ProductType", "")
        system = lockdown.all_values.get("ProductVersion", "")
        report(model, system)
        async with InstallationProxyService(lockdown) as proxy:
            apps = await proxy.lookup({"ApplicationType": "User", "ReturnAttributes": [
                "CFBundleDisplayName", "CFBundleName", "CFBundleShortVersionString", "CFBundleVersion", "Entitlements"]})
        entries = [app for app in (apps or {}).values() if "Madeira" in
                   (app.get("CFBundleName"), app.get("CFBundleDisplayName"))]
        if not entries:
            print("未识别已装 Madeira，请核对原工具。")
            return
        if len(entries) == 1:
            installed = entries[0]
            if (installed.get("CFBundleShortVersionString"), str(installed.get("CFBundleVersion"))) != BASELINE:
                print("已装版本不同，先查对应版本，不能直接套用基线。")
        async with MisagentService(lockdown) as service:
            summarize(apps or {}, [profile.plist for profile in await service.copy_all()])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", nargs="?", choices=["env", "usb", "download", "compare", "baseline"])
    parser.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args()
    action = args.action
    if not action:
        choice = input("1 环境检查   2 USB 与期限   3 下载最新版   4 比对两个文件\n"
                       "5 兼容性检查   6 仅下载 0.3.30 实验基线   0 退出\n> ").strip()
        if choice == "0":
            return
        action = {"1": "env", "2": "usb", "3": "download", "4": "compare",
                  "5": "compatibility", "6": "baseline"}.get(choice)
        if not action:
            parser.error("请选择 0 到 6。")
        if action == "compatibility":
            report(input("设备标识或英文型号（如 iPhone14,5）: "), input("系统版本（如 18.6）: ").strip())
            return
        if action == "compare":
            args.paths = [Path(input(label).strip().strip('"')).expanduser() for label in ("更新前文件: ", "更新后文件: ")]
    if action == "env":
        environment()
    elif action == "usb":
        try:
            asyncio.run(usb())
        except (ImportError, DeviceCheckError):
            raise
        except Exception:
            raise DeviceCheckError("USB 读取失败，请检查信任、驱动和依赖。") from None
    elif action in ("download", "baseline"):
        if len(args.paths) > 1:
            parser.error("请只给一个下载目录。")
        download(args.paths[0] if args.paths else Path.home() / "Downloads" / "Madeira",
                 pinned=action == "baseline")
    elif action == "compare":
        if len(args.paths) != 2 or not all(path.is_file() for path in args.paths):
            parser.error("请提供两个已有文件。")
        if args.paths[0].samefile(args.paths[1]):
            raise ValueError("请选择两个独立文件。")
        if fingerprint(args.paths[0]) != fingerprint(args.paths[1]):
            raise ValueError("文件不同，请检查内容，未写入。")
        print("两个文件的 SHA-256 一致。")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        sys.exit("已取消。")
    except ImportError:
        sys.exit("缺少匹配的 USB 依赖，见 tools/README.md。")
    except Exception as error:
        sys.exit(f"已停止：{type(error).__name__} {error}")
