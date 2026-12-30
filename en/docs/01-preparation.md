# 01 · Prepare for installation

> [Check your OS](00-compatibility.md) first. These steps cover iOS and iPadOS 26 and 27. On 18.x, use the [experimental external StikDebug setup](10-ios-18.md). On 17.x or earlier, stop before installing 0.3.30. Keep your current OS.

[Home](../../README.en.md) · [Upstream installation guide with screenshots](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/01-install-madeira.md)

## Before you start

- Check **Settings → General → About** for the model and OS version. Madeira 0.3.30 targets iOS and iPadOS 26 or later. If your OS falls outside that range, check the release requirements before changing anything.
- Have your own Apple Account, a USB data cable and Wi-Fi ready. First-time installation and pairing usually need internet access. If the phone is using cellular data, join an actual Wi-Fi network for JIT. That network can be offline.
- Allow space for Madeira, the entire game and temporary files. Check for an existing installation or old data. If you've installed Madeira before, start with [updates and renewal](07-updates-and-renewal.md).
- Connect and unlock your device. Trust your own computer and check that the right device appears in Finder on Mac or your Apple device management software on Windows. If it only charges, try another cable or USB port. Disconnect other devices for now.
- On a new device, use your own pairing record, provisioning profiles and development certificate.

## Choose an installation method

### If you don't have LocalDevVPN

Start with Wi-Fi and [WireGuard](https://apps.apple.com/us/app/wireguard/id1441195209). Download `SideStore.conf` from the [SideStore prerequisites](https://docs.sidestore.io/docs/installation/prerequisites). In WireGuard, tap **+** and import the file. The device owner should approve the VPN request. Skip the import if your SideStore tunnel already works. WireGuard or AltStore alone won't set up the connection.

1. Install iloader for your computer using the prerequisites page. Connect the device, unlock it and trust the computer. Sign in to your own Apple Account, select your device and choose **Install SideStore (Stable)**. Follow the [illustrated instructions](https://docs.sidestore.io/docs/installation/install) to trust the developer and enable Developer Mode. If sign-in fails, stop before trying again.
2. Turn on the SideStore tunnel in WireGuard. Open SideStore 0.7.0 or later and allow local network access. Go to **Settings → User Customizations**, enable **EMProxy (WireGuard) Server**, tap **Restart Now** and reopen SideStore. Use the same account you used with iloader.
3. In **My Apps**, tap the days remaining next to SideStore. Confirm that SideStore can refresh itself. If the refresh fails, check Wi-Fi, the tunnel and EMProxy before installing Madeira. Keep the tunnel connected for future SideStore installs, updates and refreshes.

### If you already have a working LocalDevVPN setup

Use your existing SideStore or AltStore installation, or install the IPA directly from a computer with [Sideloadly](https://sideloadly.io/). Keep only one copy of Madeira. Check how any third-party signing service handles your account before using it.

The upstream 0.3.30 guide also mentions [Levada 0.2.2](https://github.com/camhoc/Levada/releases/tag/v0.2.2) for desktop. This unsigned test build was released on December 27, 2026. Its author says Apple Account sign-in is still unconfirmed and advises against using it on devices that already have SideStore or AltStore. This guide hasn't tested Levada and uses other methods by default.

## Install through SideStore or AltStore

Open **Sources → +**. Check the URL against the [upstream instructions](https://github.com/willfaust/Madeira/tree/v0.3.30#install). The guide for 0.3.30 lists this source.

```text
https://raw.githubusercontent.com/camhoc/Madeira/main/apps.json
```

After verifying the source, add it, find Madeira and tap **Install**. In **My Apps**, check that Madeira appears with an expiry date. If asked to remove extensions, read [troubleshooting](08-troubleshooting.md) before proceeding.

## First launch

If prompted, go to **Settings → Privacy & Security → Developer Mode**. Turn it on, restart and confirm as directed. For an untrusted developer warning, go online and open **Settings → General → VPN & Device Management**. Verify and trust only your own developer identity. If the menu is missing, confirm that installation finished.

Once you see the library or initial setup screen, record the installation tool and expiry date. Continue to [JIT and VPN setup](04-jit-and-vpn.md). For direct installation from a computer, see [Mac](02-mac.md) or [Windows](03-windows.md).
