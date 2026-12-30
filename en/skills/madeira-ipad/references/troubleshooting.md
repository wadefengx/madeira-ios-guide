# Troubleshoot Madeira

[Installation](../SKILL.md) · [Shin Sangokumusou 4 Special controls](dw4.md)

Start with the last step that worked. Change one variable at a time and repeat the same test. If an existing game or save disappears, pause syncing, reinstalling and writing data.

<a id="backup"></a>

## Back up, update and recover

Follow these steps for a full backup. If the owner only wants renewal or a controller check, or has declined a full backup, start with [the update guide](update.md).

1. Save in-game and quit normally. Wait for writes and cloud sync to finish, then close Madeira. Record the folder referenced by the library entry, signing tool, team and bundle ID. Capture controller mode, graphics settings and in-game bindings in screenshots with personal details hidden.
2. In Files, **copy** visible Madeira data to a fresh folder on a computer or external drive. Uninstalling the app deletes any copies kept only inside it. Prioritize saves, configuration, the game library and custom controls. Check each user's Documents, Saved Games and AppData under `wine/drive_c/users`, plus the game folder. Games use different locations and filenames, so look beyond `save.dat`.
3. Keep any existing `madeira-library.json`, `madeira.cfg`, `madeira-controls.json` and similar settings files, along with the complete game folder. If space allows, back up all accessible contents of Documents. Record anything hidden from file sharing as a gap. Pairing files, Keychain items and signatures may require separate recovery.
4. Check file counts, sizes and hashes for key saves. At minimum, open the backup folder and verify readability and timestamps against the last save. An interrupted copy or an empty destination folder provides no evidence of success. Keep older backups separate.
5. Prefer an in-place update with the original team, bundle ID and tool. If an overwrite fails or the tool requests deletion or a team switch, inspect the old container and verify recoverability first. Leave the app installed. Duplicate icons may represent separate containers.
6. Compare old and new paths and timestamps, then restore missing items one file at a time. Merge only the target library entry to protect other games. Check local progress offline before resolving cloud conflicts. Relaunch and load a save to verify recovery.

### Read files with Xcode on a Mac

Run `xcrun devicectl list devices`, then `xcrun devicectl device info apps --device "$DEVICE"` to verify the actual bundle ID. Set `DEVICE`, `BUNDLE` and `REMOTE` for this installation. The remote path is relative to the container root. This example reads only the game library. The saves still need a separate backup. Use Files if the device or Xcode version lacks support.

```bash
set -eu
: "${DEVICE:?Set DEVICE}" "${BUNDLE:?Set BUNDLE}"
REMOTE='Documents/madeira-library.json'
OUT=$(mktemp -d "$HOME/Madeira-backup.XXXXXXXX")
xcrun devicectl device copy from --device "$DEVICE" \
  --domain-type appDataContainer --domain-identifier "$BUNDLE" \
  --source "$REMOTE" --destination "$OUT/library.json"
test -s "$OUT/library.json"
shasum -a 256 "$OUT/library.json"
```

Check permissions and free space before copying. On a socket error, copy ordinary files individually and verify each one. Never use `--remove-existing-content` when writing. It may empty the destination. Avoid specifying the entire Documents or wine folder as the destination for a single file. After each write, read the file back to a new local path and compare with `cmp`.

## Diagnose by symptom

| Symptom | Check first | Next step and signs of success |
| --- | --- | --- |
| Computer cannot see the iPad | Data-capable cable, unlocked device, computer trust, drivers | Get the target to appear in Finder or Apple Devices before checking the sideloading tool. |
| Sign-in fails, including `-29004` | Identify whether the error occurred during login or signing. Check time, network and tool service status. | Retry the original tool on a trusted network. Preserve the old app. Keep account details and verification codes private from the assistant. |
| App cannot be verified or suddenly stops opening | Internet access, developer trust, Developer Mode and signing expiry | Refresh with the original tool, team and bundle ID. Verify that the earliest expiry across the app and extensions has moved later, then reopen. |
| Pair with Madeira is missing | OS version, Wi-Fi, local network permission and whether pairing started in the app | Switch immediately to the system Developer Mode page. If absent, use a computer to create this device's pairing file. |
| Paired but JIT is red | Active JIT method, LocalDevVPN or WireGuard with SideStore running in the background, and conflicting VPNs | Resolve conflicts with the owner's permission. Repeat **Check setup**. For disk image download failures, check network, time, space and version before tapping **Enable JIT**. |
| Paired and LocalDevVPN connected, but JIT cannot reach the device or times out at `10.7.0.1:49152` | Check for a selected network in Settings and a Wi-Fi icon. Wi-Fi may be switched on without a connection while cellular data is active. | Join any Wi-Fi network, even one without internet. Keep or reconnect LocalDevVPN and tap **Check setup** and **Enable JIT**. Look for `[jit-loopback] reachable ... 10.7.x` and `[OK] JIT enabled...`. See [offline Wi-Fi](#offline-wifi) before considering a reinstall. |
| One game works offline, but another game or a Madeira restart requires Wi-Fi | Check `[jit-on-play]` for automatic JIT on Play, LocalDevVPN connection status and Steam offline login readiness. | Play can enable JIT without a manual tap, even after reopening Madeira in Airplane Mode with an active tunnel. Without a tunnel, first join Wi-Fi, which may be offline. For Steam, look for **Can be played offline**. Keep relevant `[jit-on-play]`, `[jit-loopback]`, `[dock-offline]` and `session-offline-*` lines locally. |
| Missing helper or Memory+ is red | Removed extensions, signing entitlements, version and whether a container tool is in use | Check development signing and extensions. Back up before considering re-signing with extensions intact using the original tool. Reduce load if memory permissions are limited. Record remaining issues. |
| Black screen or crash | Distinguish app launch failure, game launch failure and a black screen after the intro. Check JIT, Memory+, free space and current logs. | Verify the executable and asset folders. Start with that game's defaults. Use official runtimes as required by the game only for explicit missing-runtime errors. Lower resolution, retest and record the first anomaly. |
| Empty library after import | Extraction, completed copy and extra directory nesting | Tap **+** in the library and select the right EXE again. Check relative paths. Keep old entries for now. |
| Steam game stays in English after selecting Chinese | `Game language` only records a preference. Check `Installed language` and whether `Download in <language>` was tapped and finished. | In **Game details → Steam**, tap `Download in <language>` and wait for `Installed language` to change before launch. For a game offering only Traditional Chinese, select **繁體中文** per game. App 349040 fell back to English with a global Simplified Chinese preference. Downloading Traditional Chinese for that game worked on the test device. Leave `appmanifest` and game files intact. |
| Garbled text or incorrect fonts in a Steam game | Check the Steam content language separately from **Game details → Compatibility → Windows language**. | First install the content pack as above. Windows language changes Wine's code page and fonts only. |
| Game runs but controller is unresponsive | Bluetooth, input mode before launch and player 1 secondary bindings | Connect the controller, restart the game and try one empty binding. Look for J1 or a keyboard letter. Restart after changing modes. |
| B both confirms and goes back | Enter in keyboard mappings, native bindings, macros and rapid fire | Test one input method at a time. Check menus and combat separately. A global A/B swap may also affect combat. |
| Bindings disappear after quitting | Compare timestamps and contents before rebinding, after leaving settings and after a clean exit. | Use the game's own Quit command. For unchanged files, check when and where the game saves. If files changed but bindings are ignored, check cloud overwrites, device numbering, launch mode and other containers. |
| Saves disappear | Bundle ID, user folders, game version, cloud conflicts and latest write time | Copy both old and new data first. Find the last valid progress, restore a copy to the matching path and load it. Never overwrite cloud progress with an empty save. |

<a id="offline-wifi"></a>

## When Wi-Fi is unavailable

### Distinguish three connection states

- **Cellular data without a Wi-Fi connection.** Even with Wi-Fi switched on, LocalDevVPN's JIT loopback can fail. Look for `uses cell`, `Timed out connecting to 10.7.0.1:49152` or `Connection refused`. See [LocalDevVPN #31](https://github.com/jkcoxson/LocalDevVPN/issues/31) and [Madeira's JIT guide](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md#localdevvpn-cellular-data-and-the-madeira-jit-shortcut) for this cellular limitation.
- **Joined to Wi-Fi.** An internet connection is unnecessary for loopback. Joining a network restored LocalDevVPN on the tested phone. The log should show `[jit-loopback] reachable ... 10.7.x` followed by `[OK] JIT enabled and debugger attached.`
- **Airplane Mode or completely offline.** If LocalDevVPN is already connected, loopback can continue working. After reopening Madeira offline, Play can still enable JIT. The test on 2026-12-29 at 13:08 showed no internet access (log upload error `NSURLErrorDomain -1009`). In order, the local log showed `[jit-on-play] JIT is not on: enabling it, then starting the game`, `[jit-loopback] reachable ... utun5 10.7.1.1`, `[OK] JIT enabled and debugger attached.`, `[OK] Debugger detached.` and `game shown (present)`. If the tunnel is down, Airplane Mode prevents establishing a new one, as documented in the JIT guide and [LocalDevVPN #31](https://github.com/jkcoxson/LocalDevVPN/issues/31). Join Wi-Fi before connecting.

### Check whether Play enabled JIT

In 0.3.30, **Play** in the library can enable JIT automatically and then start the game. The log reads `[jit-on-play] JIT is not on: enabling it, then starting the game`. A failed loopback can interrupt this sequence before launch. Check for `[jit-loopback] reachable`, `[OK] JIT enabled...`, `[jit-on-play] JIT is on` and `[step] ... JIT on` even if nobody manually tapped **Enable JIT**.

Once active, JIT can survive network loss in the current process. Madeira runs one Wine session per process by default. To switch games, swipe up to quit and reopen Madeira. The new process runs the JIT check again on Play.

### Provide a real Wi-Fi access point

The iPhone can join an ordinary Wi-Fi network even if that network has no internet access. These offline hotspot options remain untested on the reference iPhone.

- **Travel router.** Power it on without an internet uplink, enable Wi-Fi and join its SSID.
- **Another phone or a cellular iPad.** Use Personal Hotspot if the host device supports it. The target phone only needs to join the network.
- **Mac or PC.** Use Internet Sharing with a separate upstream interface, such as USB or Ethernet. A Mac using one Wi-Fi adapter as its uplink cannot simultaneously broadcast a hotspot on that same adapter. Registering `lo0` as a network service would change system networking. That workaround is untested here and is outside the recommended setup.

After joining, reconnect LocalDevVPN and run **Check setup** and **Enable JIT**. On a standard, non-jailbroken phone, `NEHotspotConfigurationManager` lets an app join an existing network. There is no public API to create a system Wi-Fi interface or hotspot for that same phone to join. An iPhone cannot join its own Personal Hotspot. Avoid unknown “fake Wi-Fi” apps and leave system files intact. WireGuard also requires Wi-Fi.

### Check Steam offline access separately

Steam needs an online launch to save offline login details and confirm entitlement. Check for **Can be played offline** in game details. Otherwise Steam may still need Wi-Fi to sign in after JIT succeeds.

On 2026-12-29 at 12:26 and 12:59, two **online** launches of NARUTO SHIPPUDEN: Ultimate Ninja STORM 4 showed `[dock-offline] enabled=1 network=up request=0 account-saved=1 game-started-online=1` followed by `session-offline-logon-result=1`, `session-offline-entitled=1`, `session-offline-listed=1` and `game shown (game-window)`. The earlier 12:24 attempt left a run record but no app log. It is unclear whether JIT or Steam Dock blocked it. Compare JIT loopback logs separately from `[dock-offline]` and `session-offline-*` when offline behavior varies between games.

### Check signing before travel

Renewal is independent of JIT. Test a refresh with the original signing tool and a cold start with the computer disconnected. Built-in refresh availability and login methods vary by version. See [upstream refresh instructions](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md#refreshing-the-signing). Confirm the new expiry even if automatic refresh is enabled.

<a id="report"></a>

## Support request template

```text
Device model / OS version / free storage
Madeira version and build / installer / recent update
Game title and version / import method / executable filename
Pairing method / VPN / JIT status / Memory+ status
Controller model / input mode before launch / detected in-game bindings
Last successful step / shortest reproduction / expected and actual results
Time and time zone / first relevant error with a few surrounding lines
Single changes already tried / results / backup readability
```

Share only the minimum redacted excerpts. Remove account details, device IDs, tokens, certificates, pairing information and private paths.

## Fallback development signing on Mac

Use this only when the sideloading tool repeatedly fails at login and the owner already knows Xcode signing. Have the owner sign in under **Xcode → Settings → Accounts** and select their personal team. Connect and trust the target device. Use automatic signing in a temporary project to check that the team can obtain a development profile for this device. Avoid installing someone else's signing project.

The tested version required matching identifiers and provisioning profiles for the main app, JITHelper and MemoryHost. Unpack the target IPA and inspect its actual extensions and entitlements. Check the team, device, bundle ID and expiry for the main app and each extension. Use these commands locally with `TARGET` pointing to one `.app` or `.appex`. The output contains private information and must stay out of public conversations.

```bash
codesign -d --entitlements :- "$TARGET"
security cms -D -i "$TARGET/embedded.mobileprovision" | plutil -p -
```

Verify that the main app allows debugging (`get-task-allow`). If identifiers change, check extension prefixes, background pairing task IDs and URL configuration. Declaring an entitlement manually cannot grant privileges absent from the provisioning profile. Use an authorized signing tool for nested frameworks and extensions first, then the main app. Check the signature structure with `codesign --verify --deep --strict "$APP"`. In **Xcode → Devices and Simulators**, select the target and install the signed `.app`. Confirm backup and overwrite scope with the owner for existing data. After installation, follow the main guide to verify trust, JIT, Memory+, cold launch and saves separately.
