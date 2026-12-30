# 03 · Install Madeira from Windows

> [Check your OS](00-compatibility.md) first. These steps cover iOS and iPadOS 26 and 27. On 18.x, use the [experimental external StikDebug setup](10-ios-18.md). On 17.x or earlier, stop before installing 0.3.30. Keep your current OS.

[Preparation and installation options](01-preparation.md) · [Upstream screenshots](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/01-install-madeira.md)

## Set up a new device

Select Windows on the [SideStore prerequisites page](https://docs.sidestore.io/docs/installation/prerequisites). Check your system type first. The iloader setup described here doesn't support 32-bit Windows or Windows 10 on ARM. Follow the page to install iTunes and iloader, preferably with the MSI installer. The Sideloadly driver requirements below apply only to direct installation.

Follow [the setup steps](01-preparation.md) to import the WireGuard configuration, connect the device by USB, install SideStore, enable the tunnel and EMProxy, and reopen SideStore. In **My Apps**, verify that SideStore can refresh itself. Once that works, use **Sources** to install Madeira. Continue to [pairing and JIT](04-jit-and-vpn.md).

## Install an IPA directly with Sideloadly

1. On the [Sideloadly website](https://sideloadly.io/), choose Windows and select the correct architecture. Sideloadly requires the iTunes and iCloud installers from Apple's website. Use the Apple links in the download prompt. If you already use the Microsoft Store versions, check the impact on syncing, backups and accounts before changing them. Don't let an agent uninstall software automatically. Other installation tools have their own driver requirements.
2. Connect and unlock your device. Tap **Trust** and check the **iDevice** list in Sideloadly. If the device is missing, check the cable, drivers and trust settings.
3. Download the IPA from the [official release page](https://github.com/willfaust/Madeira/releases/latest) or use option 3 in the [Windows launcher](../../tools/windows/Madeira.cmd) for the latest stable release. To check the file manually in PowerShell, run `Get-FileHash -LiteralPath "C:\path\to\Madeira.ipa" -Algorithm SHA256` with the actual path. Compare the result with that release's digest.
4. Drag the IPA into Sideloadly. Use the owner's Apple Account and development signing. Click **Start** and complete authentication yourself. Keep **JITHelper** and **MemoryHost**. If the tool requires removing all extensions, check [troubleshooting](08-troubleshooting.md) first.
5. Look for the app icon, then follow [First launch](01-preparation.md#first-launch) and [JIT setup](04-jit-and-vpn.md). Record the tool you used and use it again for renewal. The Windows helper menu cannot issue certificates.
