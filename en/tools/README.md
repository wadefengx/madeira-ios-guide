# Optional tools for Madeira

[English guide](../../README.en.md) · [Check device support](../docs/00-compatibility.md) · [中文](../../tools/README.md)

You can skip these tools and follow the [Mac](../docs/02-mac.md) or [Windows](../docs/03-windows.md) guide. The scripts check your setup, download official releases and compare local files. They never ask for your accounts, sign apps, upload device information or copy your game library. Downloads contact GitHub.

## Open the English menu

Install [Python 3](https://www.python.org/downloads/) if needed. Python 3.12 is recommended. Extract the whole repository, then open a terminal in the [top-level tools folder](../../tools/), alongside `madeira.py`. Keep `cli_text.py`, `compatibility.py` and `device-database.json` there.

**macOS**

```sh
python3 -B madeira.py --lang en
```

**Windows PowerShell**

```powershell
py -3 -B madeira.py --lang en
```

Enter a number. Run the command again to choose another action. The [Mac](../../tools/mac/Madeira.command) and [Windows](../../tools/windows/Madeira.cmd) double-click launchers keep the original Chinese menu. If your OS blocks a launcher, check the source and contents. Leave system protections enabled.

## Choose a check

Run these examples from the same directory. On Windows, replace `python3` with `py -3`. Keep `--lang en` before the action.

| Menu | Command | What it does |
| --- | --- | --- |
| 1 | `python3 -B madeira.py --lang en env` | Show OS, Python, free disk space and the optional USB module. Check drivers and accounts separately. |
| 2 | `python3 -B madeira.py --lang en usb` | Read the model, OS, installed Madeira version and matching profile dates from one unlocked, already trusted USB device. See the dependency below. |
| 3 | `python3 -B madeira.py --lang en download` | Download the latest stable release and verify its SHA-256. Add a quoted destination folder to override `Downloads/Madeira` in your home directory. |
| 4 | `python3 -B madeira.py --lang en compare "before.dat" "after.dat"` | Compare two existing files. For Shin Sangokumusou 4 Special, check both input maps separately, then review the game's library entry. Keep your own backups. |
| 5 | `python3 -B compatibility.py --lang en iPhone14,5 18.6` | Check the model and OS offline. Enter a product identifier or an exact English model name in quotes, then the OS version. Option 2 also runs this check. |
| 6 | `python3 -B madeira.py --lang en baseline` | Download only 0.3.30 and check both the release digest and the pinned checksum. For the [18.x experiment](../docs/10-ios-18.md), use 6 instead of 3 after reviewing the risks. |

Downloads require a destination that supports hard links, such as a local APFS or NTFS volume. A conflicting file will stop the download. Neither download command installs anything.

## Inspect an IPA locally

```sh
python3 -B compatibility.py --lang en iPad7,11 18.7 --ipa "/path/to/Madeira-0.3.30.ipa"
```

The tool reads component versions from `Info.plist` in the archive without extracting files to disk. A successful read leaves signing, installation and playability unverified. Components may have [different minimum OS versions](../docs/10-ios-18.md).

The [offline model table](../../tools/device-database.json) uses a subset of [AppleDB](https://api.appledb.dev/device/main.json). Prefer the USB product identifier when available. RAM data covers only some models. If the model is unknown or the OS combination looks inconsistent, pause and verify before making changes.

## USB dependency for option 2 only

Ask the owner before installing dependencies. Check that Finder or Apple Devices can see the device. Use a fresh virtual environment and inspect an existing folder before reusing it. These commands install a third-party dependency from PyPI. You can also check expiry in the original signing tool.

**macOS**

```sh
python3.12 -m venv "$HOME/.madeira-usb"
"$HOME/.madeira-usb/bin/python" -m pip install pymobiledevice3==11.83.0
"$HOME/.madeira-usb/bin/python" -B madeira.py --lang en usb
```

**Windows PowerShell**

```powershell
py -3.12 -m venv "$HOME\.madeira-usb"
& "$HOME\.madeira-usb\Scripts\python.exe" -m pip install pymobiledevice3==11.83.0
& "$HOME\.madeira-usb\Scripts\python.exe" -B madeira.py --lang en usb
```

The launchers prefer the environment above. The USB check reports only the latest expiry for each exact signing identifier. It cannot confirm which profile is active, whether the certificate matches or whether it was revoked. For missing, duplicate, wildcard or renamed identifiers, check the original signing tool. Verify every required component and reopen Madeira after renewal. Keep raw output private.

Windows and USB checks still need testing on the target hardware. Stop on network, disk, certificate or signing errors and leave TLS verification enabled.
