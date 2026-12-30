---
name: madeira-ipad
description: Help iPhone and iPad owners check Madeira compatibility on iOS 18 and older devices, install Madeira, update in place, renew signing, move to another device, enable JIT, import Windows games, preserve Xbox controls, or troubleshoot an expired signature. Includes a Shin Sangokumusou 4 Special case study.
---

# Install, update and renew Madeira

> **Do not install, re-sign or grant VPN access to the archived LocalDevVPN 1.3.0 IPA marked `DO-NOT-INSTALL` in the guide's release.** Both the main app and its VPN extension failed signature verification.

**Renewal only?** Go straight to [renewing the current build](references/update.md) on any OS. Keep the installed version and skip installation and pairing.

For everything else, start with [the compatibility check](references/compatibility.md). Keep the current OS. On 18.x use only the experimental steps there and skip steps 1–3 below. On 17.x and earlier, stop the installation of 0.3.30. If the version is unclear, make no changes to the device. Steps 1–3 cover iOS and iPadOS 26 and 27.

- **Existing installation** — Read [updates, renewal and controller settings](references/update.md) first.
- **First installation** — Follow steps 1–5 below.
- **App won't open** — Use the [troubleshooting table](references/troubleshooting.md).
- **Xbox controls for Shin Sangokumusou 4 Special** — See the [case study](references/dw4.md).

## What was tested

The [0.3.30 installation guide](https://github.com/willfaust/Madeira/tree/v0.3.30) was checked on 2026-12-29. Upstream targets iOS and iPadOS 26 and later. For another release, check the [latest stable release](https://github.com/willfaust/Madeira/releases/latest) and read the instructions for the specific tag you intend to use. The steps here apply to both iPhone and iPad. Use the corresponding device name in Settings and Files.

- **iPad mini 8** — An in-place update using the same signing team and the subsequent launch worked.
- **iPhone 18 Pro Max, iOS 27.3.1** — A fresh install with free development signing worked. JIT worked with an existing installation of LocalDevVPN 1.3.0, and the owner confirmed that Shin Sangokumusou 4 Special was playable.
- **Network conditions on that iPhone** — With cellular data alone, LocalDevVPN's JIT loopback failed. Joining a Wi-Fi network restored it. The Wi-Fi network can be offline. An already connected tunnel still worked in Airplane Mode. At 13:08 the log showed loopback, JIT and game launch succeeding without internet access after reopening Madeira and tapping Play. Starting a new tunnel in Airplane Mode is a separate limitation tracked in LocalDevVPN #31.
- **Still unverified** — Other models, obtaining LocalDevVPN on a new device and the WireGuard setup need testing on the target device.

Play can enable JIT automatically. JIT can stay active in the same Madeira process after connectivity drops. To switch games, swipe up to quit Madeira, reopen it and enable JIT again.

## Before helping the owner

Check the device model, OS version, computer platform, Madeira version and source, target game, current step and any existing data. Use read-only checks where possible. Ask the owner to identify the target if several devices are connected. If you lack device access, walk the owner through one step at a time. Ask only the question needed to choose the next step.

Stay within the owner's authorization. If they ask for an explanation, investigate read-only. The owner handles sign-in, verification codes, trust prompts and VPN approval locally. Agree on the backup scope for an existing installation. Explain the impact and get authorization before changing signing teams, deleting or overwriting data, or modifying a game executable. Never request or send account details, pairing files, private keys, raw logs or game files. If versions differ from expectations or saves are missing, pause affected writes and continue with read-only checks.

## 1. Prepare

- Have a trusted Mac or Windows PC, a data cable, the owner's Apple Account, an internet-connected iPhone or iPad and a game the owner has permission to use. Allow space for the full game folder and temporary copies.
- A new device needs its own development signing, pairing and VPN configuration. Keep provisioning profiles, pairing files and device-specific renewal scripts on their original device. Retain the old device until launch, loading a save and controller checks pass on the new one.
- Download the target IPA from [Madeira Releases](https://github.com/willfaust/Madeira/releases). If a SHA-256 digest is available, run `shasum -a 256 Madeira.ipa` on Mac or `Get-FileHash .\Madeira.ipa -Algorithm SHA256` in Windows PowerShell. Stop on any mismatch with the digest for that release.

## 2. Install Madeira and open it

### If you don't have LocalDevVPN

Join Wi-Fi and install [WireGuard](https://apps.apple.com/us/app/wireguard/id1441195209). Download `SideStore.conf` from the [SideStore prerequisites](https://docs.sidestore.io/docs/installation/prerequisites). In WireGuard, tap **+** and import the file. The owner approves VPN access. Skip the import if a working SideStore tunnel already exists. WireGuard or AltStore alone is insufficient.

1. Install iloader for the computer's platform from the prerequisites page. Connect the device by cable, unlock it and trust the computer. Have the owner sign in with their Apple Account, select the target device and choose **Install SideStore (Stable)**. Follow [SideStore's illustrated steps](https://docs.sidestore.io/docs/installation/install) for developer trust and Developer Mode. Stop repeated login attempts if sign-in fails.
2. Turn on the SideStore tunnel in WireGuard. Open SideStore 0.7.0+ and allow local network access. In **Settings → User Customizations**, enable **EMProxy (WireGuard) Server**, tap **Restart Now** and reopen SideStore. Use the same account as in iloader.
3. In **My Apps**, tap the remaining days next to SideStore and verify a manual refresh. If it fails, check Wi-Fi, the tunnel and EMProxy before installing Madeira. Keep the connection active whenever installing, updating or refreshing through SideStore.

### Install through SideStore or AltStore

In **Sources**, tap **+** and use the [source URL in the README for the matching release](https://github.com/willfaust/Madeira/tree/v0.3.30#install). Verify the source before installing. Refresh with the original tool. If you need WireGuard, finish [SideStore setup](https://sidestore.io/) first.

### Install an IPA directly from the computer

The following example uses [Sideloadly](https://sideloadly.io/). For development signing on Mac, see the [signing checklist](references/update.md). Madeira 0.3.30 also mentions [Levada 0.2.2](https://github.com/camhoc/Levada/releases/tag/v0.2.2), an unsigned desktop beta released on 2026-12-27. Apple Account login remains unconfirmed. Avoid it on devices that already have SideStore or AltStore. This untested option is outside the default procedure.

1. Install the desktop app and required Apple drivers from the tool's official site. Connect over USB, unlock the device, trust the computer and verify you can select the target.
2. Select the Madeira IPA, target device and owner's Apple Account. Use development signing, retain the app extensions, click **Start** and complete verification locally. If prompted to remove extensions, keep JITHelper and MemoryHost. If the tool cannot preserve them, stop and check support.
3. If prompted, enable **Settings → Privacy & Security → Developer Mode**, restart and confirm. Under **Settings → General → VPN & Device Management**, verify and trust the owner's developer identity. Stay online.
4. Launch Madeira. Mark installation successful only when the library or first-run setup screen appears. Record the installer, version and signature expiry. Free development signing usually lasts about seven days. Refresh before expiry using the original tool and check the new date.

## 3. Pair and enable JIT

Open **Madeira → Settings → JIT**. Automatic may pick StikDebug when installed. To troubleshoot consistently, choose one method explicitly and record it. See [upstream's JIT guide](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md).

### Pair this device

- **OS 27 with Pair in Madeira** — Select **Built-in StikJIT**, turn on Wi-Fi and allow local network access. Tap **JIT setup → Pair in Madeira**. Immediately switch to **Settings → Privacy & Security → Developer Mode → Pair with Madeira** on the device. Enter the code from Madeira's notification and return to verify pairing.
- **OS 26 or no pairing button** — Use a trusted computer and the [StikDebug pairing guide](https://github.com/StikDebug/StikDebug-Guide/blob/main/pairing_file.md) to generate a pairing file for this device. For built-in JIT, use **JIT setup → Import pairing file** in Madeira. For external StikDebug, import the file in StikDebug and select it in Madeira. Always use the newest file after pairing again.

### Connect one tunnel

- **Existing LocalDevVPN** — If the phone is using cellular data, join a Wi-Fi network first. Verify the device has joined, even if the network has no internet access. Connect LocalDevVPN and return to Madeira. With a tunnel already connected, loopback and automatic JIT on Play can still work after reopening Madeira offline or in Airplane Mode. To establish a new tunnel, join Wi-Fi or leave Airplane Mode first. See [offline Wi-Fi](references/troubleshooting.md#offline-wifi). Upstream reports that LocalDevVPN has been delisted. Avoid unofficial copies. A travel router, another phone's hotspot or a computer's Internet Sharing may provide Wi-Fi without internet.
- **Without LocalDevVPN** — If SideStore already refreshed itself, keep the tunnel active and SideStore running in the background. Otherwise follow [Madeira's WireGuard instructions](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md#wireguard-instead-of-localdevvpn). Join Wi-Fi and use SideStore 0.7.0+ with [WireGuard](https://apps.apple.com/us/app/wireguard/id1441195209). From **Settings → User Customizations** in SideStore, share **Export WireGuard Config** with WireGuard. The owner approves VPN access. Enable **EMProxy (WireGuard) Server**, tap **Restart Now**, then reopen SideStore and keep it in the background. Activate the SideStore tunnel in WireGuard.

### Verify JIT

For built-in JIT, tap **Check setup** and wait for the matching developer disk image to mount. With either method, tap **Enable JIT** in Madeira. Follow the handoff prompts for external StikDebug.

Check pairing, JIT and Memory+ separately. In 0.3.30, verify JIT is on before testing a game. Memory+ depends on signing. If JIT shows a red status, use the [troubleshooting table](references/troubleshooting.md) before predicting how larger games will run.

If JIT is off after a cold start, join Wi-Fi if using cellular data, reconnect the chosen VPN and re-enable JIT. **Play** in the library can enable JIT automatically (`[jit-on-play]`). Check the log even if nobody tapped **Enable JIT**. A process can keep JIT after disconnecting. By default Madeira runs one Wine session per process, so switching games requires reopening Madeira and enabling JIT again.

## 4. Import a game

**Local folder.** Start with a complete installed or ready-to-run Windows game folder. Preserve the relative paths for game data, movies and language packs. In Files, copy the entire folder to **On My iPad → Madeira → wine → drive_c → Games → Game name**. Create `Games` if necessary. Wait until copying finishes, then check the folder size and key files. Tap **+** in Madeira's library and pick the actual game executable. A lone EXE lacks the supporting files. Avoid selecting uninstallers, drivers or updaters. If you only have an installer, follow the publisher's instructions on a supported platform first and check that migration is permitted.

**Steam.** On supported builds, choose **Sign in to Steam** in the library. The owner signs in, selects a game they own and installs it. Keep both local and cloud copies if saves conflict. Some games need separate launchers, online verification or specific drivers and may fail. See the [library guide](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/LIBRARY.md).

**Steam language packs.** In **Game details → Steam**, **Game language** only saves a preference. Under **Installed language**, tap **`Download in <language>`** (for example, **`Download in 繁體中文`**). Wait for verification and download to finish. Check that **Installed language** has changed before launching. Per-game settings override the global preference. A game with only Traditional Chinese may fall back to English if the global choice is Simplified Chinese. Select **繁體中文** for that game and download the pack. **Compatibility → Windows language** controls Wine's code page and fonts only. If the old language persists, check **Installed language** in the [troubleshooting guide](references/troubleshooting.md). Leave `appmanifest` and game files untouched.

## 5. Test and report the results

1. Start with default settings and reach the title screen. Enter a playable scene and test graphics, audio and input. If the screen goes black, record the last frame.
2. Pair a controller in Bluetooth settings before launching. Try the default or XInput mode first. If unresponsive, select **XInput and DirectInput** for that game, exit fully and restart it. Confirm the active input path with launch logs and device behavior. A stored `controllerMode` value alone is inconclusive. Some older games need the on-screen keyboard to reach control settings. Use Madeira keyboard mapping for keyboard-only games. Test menus and combat separately.
3. Save to an empty slot, exit normally, relaunch and verify progress by loading the save. Repeat a cold start with the computer disconnected. Report offline play, computer-free launch and renewal requirements separately.
4. Give the owner the device and version, launch method, verified and unverified steps, backup location, rollback procedure and next renewal date. For failures, use the [report template](references/troubleshooting.md#report) to capture a minimal reproduction.

## Use this skill in another assistant

Keep the entire `madeira-ipad/` folder together. In an assistant that supports local skills, place it in the assistant's skills directory and reload the session. For Codex, the entry file is `~/.codex/skills/madeira-ipad/SKILL.md`. Other assistants can read this file and the `references/` folder directly.

> Use $madeira-ipad to check my device, existing data and target game. Continue from the first step that hasn't passed. Tell me exactly where to tap on my device when you need me. Report installation, JIT, gameplay, controls and loading a save after restart separately.
