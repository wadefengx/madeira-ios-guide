# Run PC games on iPhone and iPad with Madeira

[简体中文](README.md#简体中文) · **English** · [Quick start](en/QUICKSTART.txt) · [Troubleshooting](en/docs/08-troubleshooting.md)

This is my unofficial setup guide for [Madeira](https://github.com/willfaust/Madeira). It covers installing the app from a Mac or Windows PC, running your own games locally, and keeping your saves and controller settings when you renew or update.

**Start with [your device and OS](en/docs/00-compatibility.md).** This guide documents [Madeira 0.3.30, build 330](https://github.com/willfaust/Madeira/releases/tag/v0.3.30). Its published requirements start at iOS or iPadOS 26. If you use a [newer release](https://github.com/willfaust/Madeira/releases/latest), check the matching instructions first.

> [!WARNING]
> The LocalDevVPN 1.3.0 archive marked `DO-NOT-INSTALL` failed signature verification for both the app and its VPN extension. Do not install it, re-sign it or grant it VPN access. For a new setup without LocalDevVPN, see [SideStore and WireGuard](en/docs/01-preparation.md).

## Pick a starting point

| What you want to do | Where to start |
| --- | --- |
| Install Madeira for the first time | [Prepare your device](en/docs/01-preparation.md) → [Mac](en/docs/02-mac.md) or [Windows](en/docs/03-windows.md) → [Pair your device and enable JIT](en/docs/04-jit-and-vpn.md) |
| Play a game | [Install through Steam or import a Windows game](en/docs/05-games.md) → [Connect a controller](en/docs/06-controllers.md) → save in a new slot, quit and reload |
| Keep an existing setup working | [Renew the signature or update in place](en/docs/07-updates-and-renewal.md). Keep the current installation until you have verified your backup. |
| Find out why a game won't start | [Check pairing, VPN and JIT](en/docs/04-jit-and-vpn.md) · [Troubleshoot by symptom](en/docs/08-troubleshooting.md) |
| Change devices or remove the app | [Back up and restore your data](en/docs/09-recovery.md) |
| Use an older device | [Experimental 18.x setup](en/docs/10-ios-18.md) · [Performance tips](en/docs/11-performance.md). On 17.x or earlier, keep your current setup and skip 0.3.30. |

## Playing Naruto Storm 4 on an iPad mini

I ran the **Steam version of NARUTO SHIPPUDEN: Ultimate Ninja STORM 4** locally on an iPad mini with the A20 Pro chip. The counter stayed near 60 FPS for most of a 22-second clip of Sasuke's Ultimate Jutsu, with a brief dip into the mid-50s. Longer sessions and other devices may perform differently.

1. After [setting up JIT](en/docs/04-jit-and-vpn.md), open **Store** in Madeira. Sign in to your own Steam account and install the game from your library.
2. If the language is wrong, select **Game language** in the game's Steam settings, then **Download in …**. Check **Installed language** before launching. [Language pack instructions](en/docs/05-games.md)
3. Connect the controller before you press **Play**. If the game won't launch without Wi-Fi, check the [local tunnel and Steam offline status](en/docs/08-troubleshooting.md) separately.

See the [device and game test matrix](en/docs/12-compatibility-matrix.md) for the iPad mini and iPhone 18 Pro Max tests, including what still needs checking. [Release history](en/CHANGELOG.md) records which build each test used.

## Downloads and optional tools

- [Get Madeira 0.3.30 and optional StikDebug 3.4.0](en/ipa/README.md). Follow the checksum instructions before signing. The source ZIP contains no IPAs, games or personal signing files.
- [Run the optional tools in English](en/tools/README.md) to check a model, compare files or verify a download. You can follow the entire setup guide without Python.
- [Xbox controller example for Shin Sangokumusou 4 Special](en/examples/dw4-controller.md)
- [Prompts for your assistant](en/AI-PROMPT.txt) · [Agent instructions](en/AGENTS.md) · [Skill with references](en/skills/madeira-ipad/SKILL.md) · [Single-file skill](en/standalone/madeira-setup/SKILL.md)

Free development signatures typically last about seven days. Check the actual expiry in your signing tool and set a reminder while the app still opens. Keep passwords, certificates, pairing records and private logs on your own device.
