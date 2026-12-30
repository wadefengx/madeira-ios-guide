# 08 · Troubleshooting

> [Check your OS](00-compatibility.md) first. These steps cover iOS and iPadOS 26 and 27. On 18.x, use the [experimental external StikDebug setup](10-ios-18.md). On 17.x or earlier, stop before installing 0.3.30. Keep your current OS.

[Home](../../README.en.md) · [Full troubleshooting guide and privacy-safe report template](../skills/madeira-ipad/references/troubleshooting.md)

| What you see | What to try first |
| --- | --- |
| The computer can't find the device | Unlock it, try another USB data cable and check trust and drivers. The OS may still see the device even if a particular tool doesn't. |
| Sign-in error `-29004` or `-20970` | Stop retrying. Check for updates to your installation tool using the [upstream installation guide](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/01-install-madeira.md). The Levada 0.2.1 notes report that since December 25, 2026, Apple can return `-20970` even for valid credentials. Older tools may need an update. |
| Prompt to remove extensions | Keep **JITHelper** and **MemoryHost**. If the tool can only remove all extensions, stop and check its support. Read the [extension checklist](../skills/madeira-ipad/references/update.md) for the 0.3.30 external VPN signing example. Leave unfamiliar extensions intact. |
| Untrusted developer or verification failure | Check Developer Mode, network access and certificate expiry. See [first launch](01-preparation.md#first-launch) or [renewal](07-updates-and-renewal.md). |
| Paired, but JIT is red | Check [pairing on this device, the tunnel, SideStore's background service and the developer disk image](04-jit-and-vpn.md). |
| Paired and LocalDevVPN connected, but JIT can't reach the device or times out at `10.7.0.1:49152` | Check for a selected network in Settings and a Wi-Fi icon. If you're on cellular or Wi-Fi is enabled but disconnected, join an actual Wi-Fi network and reconnect LocalDevVPN. The network can be offline. See [offline hotspot options](../skills/madeira-ipad/references/troubleshooting.md#offline-wifi). |
| One game runs offline, but switching games or restarting Madeira requires Wi-Fi | Look for `[jit-on-play]` and check whether LocalDevVPN stayed connected. **Play** can enable JIT automatically even if you never tapped **Enable JIT**. In Airplane Mode, reopening Madeira can still work if the tunnel stayed up. Otherwise join Wi-Fi first, even without internet access. For Steam, also check offline sign-in and look for **Can be played offline** in the game details. See the [offline troubleshooting guide](../skills/madeira-ipad/references/troubleshooting.md#offline-wifi). |
| No Wi-Fi nearby | A stock iPhone has no public API for creating its own Wi-Fi access point for this purpose. Try an offline travel router or another device's hotspot. An existing LocalDevVPN tunnel can keep working in Airplane Mode, but you can't establish one there. See [offline options](../skills/madeira-ipad/references/troubleshooting.md#offline-wifi). |
| Memory+ is off | Check JIT first. Memory+ depends on signing entitlements. Leave the app installed while you investigate. |
| Black screen | Note the last visible frame. Check JIT, the selected game executable and the game files. Change one thing at a time and retry. |
| A Steam game still opens in English after you select Chinese | **Game language** stores a preference. In **Game details → Steam**, tap **`Download in <language>`**. Wait for **Installed language** to change before launching. For *NARUTO SHIPPUDEN: Ultimate Ninja STORM 4*, select **繁體中文** for the game, then tap **`Download in 繁體中文`**. The game offers Traditional Chinese and falls back to English with a global Simplified Chinese preference. |
| Steam text is garbled or the font looks wrong | Download the Steam language pack as described above. **Game details → Compatibility → Windows language** controls Wine's code page and fonts only. Leave `appmanifest` and game files unchanged. |
| Old saves or games are missing | **Stop syncing and writing data.** Check the previous container, game paths and backups. See [recovery](09-recovery.md). |
