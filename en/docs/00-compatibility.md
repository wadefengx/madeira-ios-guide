# 00 · Check your device first

[Home](../../README.en.md) · [Device and game compatibility](12-compatibility-matrix.md)

**Just renewing a signature?** Go straight to [07 · Updates and renewal](07-updates-and-renewal.md). You can skip the trial installation and pairing steps.

Open **Settings → General → About**. Check both the **Model Name** and the **iOS or iPadOS Version**. The number in the model name tells you which device you have. You can leave the OS as it is and keep your serial number private. If your games already work, keep your current installation.

| Installed OS | Next step for Madeira 0.3.30 |
| --- | --- |
| 18.x, such as an iPhone 13 on iOS 18.6 | Read the [experimental setup for older systems](10-ios-18.md). Use external StikDebug and skip the built-in JIT steps. |
| 26.x | [Prepare for installation](01-preparation.md). Generate a pairing file for this device on your computer. |
| 27.x | [Prepare for installation](01-preparation.md). Try in-app pairing first if available. |
| 17.x or earlier | Your OS falls below the minimum required by Madeira 0.3.30. Keep your existing setup and stop here. |
| Other or unknown | Check the exact OS and the official release requirements before making changes. |

## Optional device check

If you have Python, extract the entire project and double-click the [Mac launcher](../../tools/mac/Madeira.command) or [Windows launcher](../../tools/windows/Madeira.cmd). These launchers use the Chinese menu. For an English menu, open the project's top-level `tools` directory in Terminal or PowerShell and run `python3 -B madeira.py --lang en` on macOS or `py -3 -B madeira.py --lang en` on Windows.

- **Option 5** checks an English model name such as `iPhone 13` or a product identifier such as `iPad11,1`. Enter the OS version separately, for example `18.6`.
- **Option 2** reads the details over an existing trusted USB connection. Install the optional dependency in the [tools guide](../tools/README.md) first.
- Without Python, use the table above.

Use the product identifier instead of the A-number on the back of the device. Wi-Fi and cellular variants can have different identifiers. If the tool reports `待核对` (needs review), check Apple's [iPhone](https://support.apple.com/guide/iphone/iphone-models-compatible-with-ios-26-iphe3fa5df43/26) or [iPad](https://support.apple.com/en-au/guide/ipad/ipad213a25b2/26/ipados/26) list. The tool catches some obvious mismatches. It cannot confirm every device and OS combination and never upgrades the OS.

Chip and RAM details come from an offline snapshot of the [AppleDB device catalog](https://api.appledb.dev/device/main.json). Some models and RAM values are missing. Leave unknown values blank. Physical RAM, the memory iOS lets Madeira use, and free storage are three different limits.
