"""Offline Madeira compatibility triage. No device changes or IPA extraction."""
import argparse
import json
import plistlib
import re
import zipfile
from pathlib import Path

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
        raise ValueError("系统版本请用 18.6、26.1 或 27 等数字，不要含设备名称。")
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
    "stop": "停止安装 0.3.30：低于主程序 18.0 门槛。保留已有环境。",
    "review": "待核对：未收录型号、版本或型号与系统组合可疑。先查关于本机和官方版本要求，暂停安装。",
    "experimental": "实验路线：低于官方 26 门槛。内置 JIT 不适用。先看 docs/10，外部 StikDebug 需真机验证。",
    "file": "满足官方系统门槛。按 docs/04 用本设备配对文件，不使用系统 27 的应用内配对。",
    "pair": "满足官方系统门槛。按 docs/04 优先应用内配对，缺入口时用本设备配对文件。",
}


def report(model, system):
    decision = route(model, system)
    identifier, device = lookup(model)
    matches = variants(model)
    if matches:
        identifier = " / ".join(matches)
        device = {"name": model.strip(), "chip": DEVICES[matches[0]]["chip"]}
    print("设备", identifier or "待核对", device.get("name", ""), "系统", system)
    print("芯片", device.get("chip", "未知"), "标称 RAM",
          f"{device['ram_gb']} GB" if "ram_gb" in device else "未知", "（非应用可用内存）")
    print("仅按 Madeira 0.3.30 (330) 评估。保留系统，不自动安装或升级。")
    print(MESSAGES[decision])
    return decision


def inspect_ipa(path, system):
    current = version(system)
    root = "Payload/Madeira.app/"
    with zipfile.ZipFile(path) as archive:
        selected = [item for item in archive.infolist() if item.filename == root + "Info.plist" or
                    re.fullmatch(r"Payload/Madeira\.app/(PlugIns/[^/]+\.appex|Frameworks/[^/]+\.framework)/Info.plist", item.filename)]
        names = {item.filename for item in selected}
        if root + "Info.plist" not in names or len(names) != len(selected) or len(names) > 100:
            raise ValueError("无法唯一定位 Madeira 元数据。")
        for item in sorted(selected, key=lambda entry: (len(entry.filename), entry.filename)):
            if item.file_size > 1024 * 1024:
                raise ValueError("Info.plist 异常大。")
            info = plistlib.loads(archive.read(item))
            if item.filename == root + "Info.plist":
                pair = str(info.get("CFBundleShortVersionString")), str(info.get("CFBundleVersion"))
                print("IPA", *pair, "设备族", info.get("UIDeviceFamily", "未知"))
                if pair != BASELINE:
                    print("版本不同：暂停套用 0.3.30 路线。")
            minimum = info.get("MinimumOSVersion")
            state = "未知"
            if minimum:
                state = "高于当前系统，需复核" if version(str(minimum)) > current else "未超出"
            print(item.filename.split("/")[-2], minimum or "未声明", state)
    print("仅核对 Info.plist，不验证来源、签名、动态加载或可玩性。")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model", help="ProductType or exact device name")
    parser.add_argument("system", help="e.g. 18.6")
    parser.add_argument("--ipa", type=Path)
    args = parser.parse_args()
    try:
        report(args.model, args.system)
        if args.ipa:
            inspect_ipa(args.ipa, args.system)
    except (OSError, ValueError, TypeError, AttributeError, zipfile.BadZipFile, plistlib.InvalidFileException, RuntimeError) as error:
        parser.error(f"检查停止：{error}")


if __name__ == "__main__":
    main()
