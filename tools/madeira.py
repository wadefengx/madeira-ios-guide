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

if __package__:
    from .cli_text import parse_args, tr
    from .compatibility import BASELINE, report
else:
    from cli_text import parse_args, tr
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
        raise ValueError(tr("不是受支持的稳定版，请人工核对。", "Unsupported stable release. Check the release manually."))
    filename = f"Madeira-{tag[1:]}.ipa"
    url = f"https://github.com/{REPO}/releases/download/{tag}/{filename}"
    matches = [item for item in data["assets"] if item["name"] == filename and item["browser_download_url"] == url]
    if len(matches) != 1 or not re.fullmatch(r"sha256:[a-f0-9]{64}", matches[0].get("digest") or ""):
        raise ValueError(tr(
            "未找到唯一官方 IPA 和 SHA-256，已停止。",
            "Stopped. Expected one official IPA with a SHA-256 digest.",
        ))
    return filename, url, matches[0]["digest"][7:]


def request(url):
    response = urllib.request.urlopen(url, timeout=60)
    if not response.geturl().startswith("https://"):
        response.close()
        raise ValueError(tr("非 HTTPS 地址。", "An HTTPS URL is required."))
    return response


def download(folder, pinned=False):
    with request(PINNED_API if pinned else API) as response:
        name, url, expected = asset(json.load(response))
    if pinned and (name != f"Madeira-{BASELINE[0]}.ipa" or expected != PINNED_SHA256):
        raise ValueError(tr(
            "发布版本或摘要与 0.3.30 研究基线不一致，已停止。",
            "The release or checksum differs from the 0.3.30 baseline. Download stopped.",
        ))
    print(name, expected, flush=True)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / name
    if target.is_symlink() or (target.exists() and fingerprint(target) != expected):
        raise ValueError(tr(
            "目标冲突，未覆盖。请换目录。",
            "Destination conflict. Choose another directory. No file was overwritten.",
        ))
    if not target.exists():
        with tempfile.TemporaryDirectory(dir=folder) as staging:
            candidate = Path(staging) / name
            with request(url) as response, candidate.open("xb") as output:
                shutil.copyfileobj(response, output, 1024 * 1024)
            if fingerprint(candidate) != expected:
                raise ValueError(tr("摘要不匹配，已丢弃本次下载。", "Checksum mismatch. The new download was discarded."))
            os.link(candidate, target)
    print(tr("SHA-256 一致，未安装。", "SHA-256 verified. The file has not been installed."), target)


def environment():
    print(platform.system(), platform.release(), "Python", platform.python_version())
    print(tr("用户目录剩余 GiB", "Free space on the home volume (GiB)"), shutil.disk_usage(Path.home()).free // 1024**3)
    if sys.platform == "darwin":
        xcrun = shutil.which("xcrun") or tr(
            "未发现，普通直装不要求 Xcode", "not found (ordinary direct installs do not need Xcode)"
        )
        print(tr("xcrun 路径", "xcrun path"), xcrun)
    elif sys.platform == "win32":
        print(tr(
            "Sideloadly 用户请在已安装应用中核对网页版 iTunes、iCloud。",
            "For Sideloadly, check that iTunes and iCloud from Apple's website appear in Installed apps.",
        ))
    from importlib.util import find_spec
    usb_status = tr("已发现", "found") if find_spec("pymobiledevice3") else tr(
        "未安装，见 tools/README.md", "missing (see en/tools/README.md)"
    )
    print(tr("可选 USB 模块", "Optional USB module"), usb_status)


def summarize(apps, profiles):
    candidates = [app for app in apps.values() if app.get("CFBundleDisplayName") == "Madeira"
                  or app.get("CFBundleName") == "Madeira"]
    if len(candidates) != 1:
        raise DeviceCheckError(tr(
            "无法唯一识别 Madeira，改用原安装工具检查。",
            "Could not identify a single Madeira installation. Check your original signing tool.",
        ))
    app = candidates[0]
    print("Madeira", app.get("CFBundleShortVersionString"), app.get("CFBundleVersion"))
    identity = app.get("Entitlements", {}).get("application-identifier")
    if not identity:
        raise DeviceCheckError(tr(
            "无法读取签名标识，期限未验证。",
            "Signing identifier unavailable. Expiry could not be verified.",
        ))
    for suffix in ("", ".JITHelper", ".MemoryHost", ".Tunnel"):
        expiries = [profile["ExpirationDate"] for profile in profiles
                    if profile.get("Entitlements", {}).get("application-identifier") == identity + suffix]
        if not expiries and suffix == ".Tunnel":
            continue
        stamp = tr("未找到精确匹配", "no exact match")
        if expiries:
            latest = max(expiries)
            if latest.tzinfo is None:
                latest = latest.replace(tzinfo=timezone.utc)
            stamp = latest.astimezone().isoformat()
        print(suffix or tr("主程序", "Main app"), stamp)
    print(tr(
        "仅显示同标识描述文件最晚日期，不证明实际签名、扩展或续签有效。",
        "Only the latest matching profile expiry is shown. Verify signing, extensions and renewal separately.",
    ))


async def usb():
    from pymobiledevice3.lockdown import create_using_usbmux
    from pymobiledevice3.services.installation_proxy import InstallationProxyService
    from pymobiledevice3.services.misagent import MisagentService
    from pymobiledevice3.usbmux import list_devices

    devices = [device for device in await list_devices() if device.is_usb]
    if len(devices) != 1:
        raise DeviceCheckError(tr(
            f"发现 {len(devices)} 台 USB 设备，请只连接一台已信任的目标设备。",
            f"Found {len(devices)} USB devices. Connect only the trusted device you want to check.",
        ))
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
            print(tr("未识别已装 Madeira，请核对原工具。", "Madeira was not detected. Check your original signing tool."))
            return
        if len(entries) == 1:
            installed = entries[0]
            if (installed.get("CFBundleShortVersionString"), str(installed.get("CFBundleVersion"))) != BASELINE:
                print(tr(
                    "已装版本不同，先查对应版本，不能直接套用基线。",
                    "Different build installed. Check its own requirements before using this baseline.",
                ))
        async with MisagentService(lockdown) as service:
            summarize(apps or {}, [profile.plist for profile in await service.copy_all()])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", nargs="?", choices=["env", "usb", "download", "compare", "baseline"])
    parser.add_argument("paths", nargs="*", type=Path)
    args = parse_args(parser)
    action = args.action
    if not action:
        choice = input(tr(
            "1 环境检查   2 USB 与期限   3 下载最新版   4 比对两个文件\n"
            "5 兼容性检查   6 仅下载 0.3.30 实验基线   0 退出\n> ",
            "1 Environment   2 USB and expiry   3 Download latest   4 Compare files\n"
            "5 Check compatibility   6 Download 0.3.30 only   0 Quit\n> ",
        )).strip()
        if choice == "0":
            return
        action = {"1": "env", "2": "usb", "3": "download", "4": "compare",
                  "5": "compatibility", "6": "baseline"}.get(choice)
        if not action:
            parser.error(tr("请选择 0 到 6。", "Choose a number from 0 to 6."))
        if action == "compatibility":
            report(
                input(tr("设备标识或英文型号（如 iPhone14,5）: ", "Product type or English model name (e.g. iPhone14,5): ")),
                input(tr("系统版本（如 18.6）: ", "OS version (e.g. 18.6): ")).strip(),
            )
            return
        if action == "compare":
            labels = (tr("更新前文件: ", "Before: "), tr("更新后文件: ", "After: "))
            args.paths = [Path(input(label).strip().strip('"')).expanduser() for label in labels]
    if action == "env":
        environment()
    elif action == "usb":
        try:
            asyncio.run(usb())
        except (ImportError, DeviceCheckError):
            raise
        except Exception:
            raise DeviceCheckError(tr(
                "USB 读取失败，请检查信任、驱动和依赖。",
                "USB check failed. Check device trust, drivers and dependencies.",
            )) from None
    elif action in ("download", "baseline"):
        if len(args.paths) > 1:
            parser.error(tr("请只给一个下载目录。", "Specify only one download folder."))
        download(args.paths[0] if args.paths else Path.home() / "Downloads" / "Madeira",
                 pinned=action == "baseline")
    elif action == "compare":
        if len(args.paths) != 2 or not all(path.is_file() for path in args.paths):
            parser.error(tr("请提供两个已有文件。", "Provide two existing files."))
        if args.paths[0].samefile(args.paths[1]):
            raise ValueError(tr("请选择两个独立文件。", "Select two separate files."))
        if fingerprint(args.paths[0]) != fingerprint(args.paths[1]):
            raise ValueError(tr("文件不同，请检查内容，未写入。", "The files differ. Check the contents. Nothing was written."))
        print(tr("两个文件的 SHA-256 一致。", "The SHA-256 hashes match."))


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        sys.exit(tr("已取消。", "Cancelled."))
    except ImportError:
        sys.exit(tr(
            "缺少匹配的 USB 依赖，见 tools/README.md。",
            "Missing compatible USB dependency. See en/tools/README.md.",
        ))
    except Exception as error:
        sys.exit(tr(f"已停止：{type(error).__name__} {error}", f"Stopped. {type(error).__name__} {error}"))
