"""Offline Madeira compatibility triage. No device changes or IPA extraction."""
import argparse
import json
import plistlib
import re
import zipfile
from pathlib import Path

if __package__:
    from .cli_text import parse_args, tr
else:
    from cli_text import parse_args, tr

DEVICES = json.loads(Path(__file__).with_name("device-database.json").read_text(encoding="utf-8"))
BASELINE = ("0.3.30", "330")
ALIASES = {
    "ipad7": ("iPad7,11", "iPad7,12"),
    "ipad8": ("iPad11,6", "iPad11,7"),
    "ipad9": ("iPad12,1", "iPad12,2"),
    "ipad10": ("iPad13,18", "iPad13,19"),
    "ipadmini5": ("iPad11,1", "iPad11,2"),
    "ipadmini6": ("iPad14,1", "iPad14,2"),
    "ipadmini7": ("iPad16,1", "iPad16,2"),
    "ipadmini8": ("iPad19,1", "iPad19,2"),
    "ipadair3": ("iPad11,3", "iPad11,4"),
}


def variants(model):
    return ALIASES.get("".join(model.casefold().split()), ())


def version(value):
    if not re.fullmatch(r"[1-9]\d?(?:\.\d{1,3}){0,2}", value):
        raise ValueError(tr(
            "系统版本请用 18.6、26.1 或 27 等数字，不要含设备名称。",
            "Enter only the OS version, such as 18.6, 26.1 or 27. Leave out the device name.",
        ))
    parts = tuple(map(int, value.split(".")))
    return parts + (0,) * (3 - len(parts))


def lookup(model):
    normalized = model.strip().casefold()
    for identifier, device in DEVICES.items():
        if normalized in (identifier.casefold(), device["name"].casefold()):
            return identifier, device
    return None, {}


def route(model, system):
    major = version(system)[0]
    matches = variants(model)
    if matches:
        decisions = {route(identifier, system) for identifier in matches}
        return decisions.pop() if len(decisions) == 1 else "review"
    identifier, device = lookup(model)
    if major < 18:
        return "stop"
    if not identifier or major not in (18, 26, 27):
        return "review"
    family, generation = re.fullmatch(r"(iPhone|iPad)(\d+),\d+", identifier).groups()
    generation = int(generation)
    if family == "iPhone":
        if generation < 11 or (major >= 26 and generation < 12) or (major == 18 and generation >= 18):
            return "review"
    elif generation < 8 and not (major == 18 and identifier in ("iPad7,11", "iPad7,12")):
        return "review"
    if major == 18:
        if device["chip"] in ("A20 Pro", "M5", "M6"):
            return "review"
        return "experimental"
    return "file" if major == 26 else "pair"


MESSAGES = {
    "stop": (
        "停止安装 0.3.30：低于主程序 18.0 门槛。保留已有环境。",
        "Stop. The main app in 0.3.30 requires at least OS 18.0. Keep your existing setup.",
    ),
    "review": (
        "待核对：未收录型号、版本或型号与系统组合可疑。先查关于本机和官方版本要求，暂停安装。",
        "Needs review. Check the model and OS in Settings > General > About against the release requirements before installing.",
    ),
    "experimental": (
        "实验路线：低于官方 26 门槛。内置 JIT 不适用。先看 docs/10，外部 StikDebug 需真机验证。",
        "Experimental. Below the official minimum of 26. Skip built-in JIT. See en/docs/10-ios-18.md for external StikDebug testing.",
    ),
    "file": (
        "满足官方系统门槛。按 docs/04 用本设备配对文件，不使用系统 27 的应用内配对。",
        "Meets the OS requirement. Use this device's pairing file. In-app pairing requires 27. See en/docs/04-jit-and-vpn.md.",
    ),
    "pair": (
        "满足官方系统门槛。按 docs/04 优先应用内配对，缺入口时用本设备配对文件。",
        "Meets the OS requirement. Try in-app pairing first. If unavailable, use this device's pairing file. See en/docs/04-jit-and-vpn.md.",
    ),
}


def report(model, system):
    decision = route(model, system)
    identifier, device = lookup(model)
    matches = variants(model)
    if matches:
        identifier = " / ".join(matches)
        device = {"name": model.strip(), "chip": DEVICES[matches[0]]["chip"]}
    print(tr("设备", "Device"), identifier or tr("待核对", "needs review"), device.get("name", ""), tr("系统", "OS"), system)
    unknown = tr("未知", "unknown")
    ram = f"{device['ram_gb']} GB" if "ram_gb" in device else unknown
    print(tr("芯片", "Chip"), device.get("chip", unknown), tr("标称 RAM", "Physical RAM"),
          ram, tr("（非应用可用内存）", "(the app can use less)"))
    print(tr(
        "仅按 Madeira 0.3.30 (330) 评估。保留系统，不自动安装或升级。",
        "For Madeira 0.3.30 (330) only. Keep your current OS. No automatic installation or upgrade.",
    ))
    print(tr(*MESSAGES[decision]))
    return decision


def inspect_ipa(path, system):
    current = version(system)
    root = "Payload/Madeira.app/"
    with zipfile.ZipFile(path) as archive:
        selected = [item for item in archive.infolist() if item.filename == root + "Info.plist" or
                    re.fullmatch(r"Payload/Madeira\.app/(PlugIns/[^/]+\.appex|Frameworks/[^/]+\.framework)/Info.plist", item.filename)]
        names = {item.filename for item in selected}
        if root + "Info.plist" not in names or len(names) != len(selected) or len(names) > 100:
            raise ValueError(tr("无法唯一定位 Madeira 元数据。", "Could not uniquely identify the Madeira metadata."))
        for item in sorted(selected, key=lambda entry: (len(entry.filename), entry.filename)):
            if item.file_size > 1024 * 1024:
                raise ValueError(tr("Info.plist 异常大。", "Info.plist is unusually large."))
            info = plistlib.loads(archive.read(item))
            if item.filename == root + "Info.plist":
                pair = str(info.get("CFBundleShortVersionString")), str(info.get("CFBundleVersion"))
                print("IPA", *pair, tr("设备族", "device family"), info.get("UIDeviceFamily", tr("未知", "unknown")))
                if pair != BASELINE:
                    print(tr(
                        "版本不同：暂停套用 0.3.30 路线。",
                        "The version differs. Pause before following the 0.3.30 instructions.",
                    ))
            minimum = info.get("MinimumOSVersion")
            state = tr("未知", "unknown")
            if minimum:
                if version(str(minimum)) > current:
                    state = tr("高于当前系统，需复核", "above your OS version, review required")
                else:
                    state = tr("未超出", "within the OS version limit")
            print(item.filename.split("/")[-2], minimum or tr("未声明", "unspecified"), state)
    print(tr(
        "仅核对 Info.plist，不验证来源、签名、动态加载或可玩性。",
        "Info.plist check only. Verify origin, signatures, loading and gameplay separately.",
    ))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model", help="ProductType or exact device name")
    parser.add_argument("system", help="e.g. 18.6")
    parser.add_argument("--ipa", type=Path)
    args = parse_args(parser)
    try:
        report(args.model, args.system)
        if args.ipa:
            inspect_ipa(args.ipa, args.system)
    except (OSError, ValueError, TypeError, AttributeError, zipfile.BadZipFile, plistlib.InvalidFileException, RuntimeError) as error:
        parser.error(tr(f"检查停止：{error}", f"Check stopped. {error}"))


if __name__ == "__main__":
    main()
