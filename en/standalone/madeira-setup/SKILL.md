---
name: madeira-setup
description: Help an iPhone or iPad owner install Madeira from a Mac or Windows PC, check older OS versions such as iOS 18, set up pairing, VPN and JIT, troubleshoot startup, renew signing or update in place while preserving games, saves and Xbox controller mappings. Use this skill for requests that spell Madeira as maderia too.
---

# Install and maintain Madeira

> **LocalDevVPN 1.3.0 marked `DO-NOT-INSTALL` in the guide's release is for archival use only.** Both the app and its VPN extension failed signature verification. Do not install it, re-sign it or grant it VPN permissions.

This file works on its own. Give it to an agent that reads Markdown or save it as `madeira-setup/SKILL.md` in the agent's skills directory. Downloads require internet access. You can use your own computer and account without the author's scripts.

> Please use this skill to check my device and help me install Madeira. Keep my current OS and data. Whenever I need to do something myself, tell me where to tap and what I should see if it worked.

## 1. Identify the task

Start with read-only checks. Identify the computer platform, target device, full OS version, existing Madeira version and build, installation tool and data the owner wants to keep. Ask only for missing information. If several devices are connected, have the owner choose one. If the device is inaccessible, ask the owner to check **Settings → General → About** and share only the model and OS version.

| Owner's goal | Where to start |
| --- | --- |
| Advice only | Explain what is possible and what remains unknown. Do not download or change anything. |
| Renew signing only | On any OS, go straight to the renewal instructions in section 5 and stop there. Keep the current installation, version and pairing. |
| First install | Follow sections 2–4. |
| Update or move to another device | Read section 5 before assessing the target release. |
| Madeira opens but the game does not run | Use section 4 to identify the last successful step. Keep the app and OS in place. Avoid a reset. |

Preserve the current OS by default. Stay within the owner's authorization for this task. The owner signs in, enters verification codes and handles trust prompts, Developer Mode and VPN permissions. Never request passwords, keys, pairing files, unique device identifiers or full logs. If you cannot control the interface, give one step at a time, explain how to verify it and wait for the owner's response.

## 2. Check compatibility and verify the download

For a standard first install, check the [latest stable Madeira release](https://github.com/willfaust/Madeira/releases/latest) and the installation instructions for its tag. The table below covers **[0.3.30 build 330](https://github.com/willfaust/Madeira/releases/tag/v0.3.30)** on iOS and iPadOS. Check again for any other release.

| Current OS | What to do for 0.3.30 |
| --- | --- |
| 27.x | Meets the published OS requirement. Try in-app pairing first. |
| 26.x | Meets the published OS requirement. Use a pairing file for this device. |
| 18.x | Outside the official installation guide. Explain the risks. Try external StikDebug only if the owner agrees to an experiment. Skip built-in JIT. |
| 17.x or earlier | Stop. The main app requires at least 18.0. Preserve the existing setup. |
| Unknown, other version or a model and OS that seem inconsistent | Verify the release requirements and device support before installing. |

**For the 18.x experiment only**, download `Madeira-0.3.30.ipa` from the specific 0.3.30 release above. Avoid sources that automatically select the newest version. The expected SHA-256 is `258c344a07540876ceccacab9577ada3f82739b8e383059bbbd1f55d8dc68466`.

The main app lists 18.0 as its minimum, JITHelper requires 26.0 and DXMTNative lists 27.2. [Madeira's setup code](https://github.com/willfaust/Madeira/blob/v0.3.30/app/Madeira/JITSetup.swift#L1023-L1045) suggests StikDebug on older systems. Extensions or graphics components may still fail. The full process on 18.x remains unverified. If installation is rejected, record the component and error code, then stop. Do not edit the minimum OS fields or strip all extensions.

**For every IPA**, substitute its actual path in the command for your platform. Compare the result with the official digest for that exact release. Stop on a mismatch or an uncertain source. Avoid packages re-signed by someone else.

| Platform | Command |
| --- | --- |
| Mac Terminal | `shasum -a 256 "Madeira-0.3.30.ipa"` |
| Windows PowerShell | `Get-FileHash -LiteralPath "Madeira-0.3.30.ipa" -Algorithm SHA256` |

## 3. Choose one installation method

Prepare a USB data cable, Wi-Fi, enough free storage and the owner's Apple Account. Installation and pairing usually require internet access. For JIT on a phone using cellular data, join an actual Wi-Fi network first. That network can be offline. Unlock the device, trust the owner's computer and check the target in Finder or Apple's device management software on Windows. Use the owner's signing identity.

### Without LocalDevVPN, start with SideStore and WireGuard

1. Follow the [SideStore prerequisites](https://docs.sidestore.io/docs/installation/prerequisites) for Mac or Windows. Install the appropriate drivers and iloader. Install [WireGuard](https://apps.apple.com/us/app/wireguard/id1441195209) on the device. Download `SideStore.conf` from the prerequisites page and use **+** in WireGuard to import it from a file. Skip the import if a working tunnel already exists.
2. Follow the [illustrated SideStore installation guide](https://docs.sidestore.io/docs/installation/install). Have the owner sign in to iloader, select the device and choose **Install SideStore (Stable)**. When prompted, enable **Settings → Privacy & Security → Developer Mode**, restart and confirm. Under **General → VPN & Device Management**, trust only the owner's developer identity.
3. Join Wi-Fi and turn on the SideStore tunnel in WireGuard. Open SideStore 0.7.0 or later and allow local network access. Under **Settings → User Customizations**, enable **EMProxy (WireGuard) Server**. Tap **Restart Now** and reopen SideStore. Use the same account as in iloader. In **My Apps**, tap the days remaining next to SideStore to confirm it can refresh itself. Resolve any tunnel or sign-in issue before proceeding.
4. In **My Apps → +**, choose the verified local Madeira IPA. Leave SideStore running in the background. See [Madeira's illustrated WireGuard guide](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/16-jit-with-wireguard.md).

### With an existing LocalDevVPN setup or signing tool

Keep a working signing tool if available. Another option is to download [Sideloadly](https://sideloadly.io/) for the computer. On Windows, check the site's requirements for the web downloads of iTunes and iCloud. Do not remove existing software without permission. Check the **iDevice** selection, drag in the IPA, use the owner's account for development signing and click **Start**. Follow the prompts to enable Developer Mode and trust the owner's developer identity.

Madeira's 0.3.30 guide also mentions [Levada 0.2.2](https://github.com/camhoc/Levada/releases/tag/v0.2.2) for computers. It was released on December 27, 2026 as an unsigned beta. Its author had yet to confirm Apple Account sign-in and warned against using it on devices with SideStore or AltStore already installed. This guide has no test results for Levada. Avoid using it as the default.

The [LocalDevVPN developer](https://github.com/jkcoxson/LocalDevVPN#download) states that sideloading it yourself requires VPN entitlements from a paid developer account. Previous users can check their App Store purchase history. Do not steer free-account users toward VPN packages from unknown sources.

### Check the install

Whichever method you use, preserve the debugging permissions in the development signature. Keep JITHelper and MemoryHost. Pause if a tool forces extension removal, repeatedly reports account errors or asks to delete the existing app. Check the tool and the exact error first. Open Madeira. The library or first-run setup screen confirms that the app can start.

## 4. Pair the device, enable JIT and try a game

Madeira uses just-in-time compilation (JIT) to run games. Confirm that the selected VPN works. Run only one VPN at a time. Follow [Madeira's JIT guide](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md) and explicitly choose a method in **Settings → JIT**.

### Check the network

- **Cellular data or Wi-Fi turned on without a connection.** LocalDevVPN's JIT loopback can fail. Join a Wi-Fi network, even one without internet access, and then connect LocalDevVPN.
- **Airplane Mode or no network.** An already connected LocalDevVPN tunnel can keep loopback working. Even a fresh Madeira process can enable JIT when the owner taps **Play**. If the tunnel was disconnected, leave Airplane Mode and join Wi-Fi before establishing it.
- **No Wi-Fi nearby.** An offline travel router or a hotspot on another device can provide a real Wi-Fi connection. A standard non-jailbroken iPhone has no public API to create its own Wi-Fi access point. Avoid apps from unknown sources claiming to simulate Wi-Fi.

Tapping **Play** in the library can automatically enable JIT. When switching games, swipe up to close Madeira and reopen it. The new process goes through JIT activation again. A successful launch without manually tapping **Enable JIT** can still use JIT.

### Pair using the correct method

- **27.x** — Select **Built-in StikJIT**, allow local network access and tap **JIT setup → Pair in Madeira**. In system settings, open **Privacy & Security → Developer Mode → Pair with Madeira**. The owner enters the code from the notification. If the option is missing, follow the pairing file steps for 26.x.
- **26.x** — On a trusted computer, follow the [pairing instructions](https://github.com/StikDebug/StikDebug/blob/main/PAIRING.md) to generate a file for this device. In Madeira, open **JIT setup → Import pairing file**.
- **18.x experiment** — Check the [official StikDebug repository](https://github.com/StikDebug/StikDebug) for an installation method compatible with this exact OS version. Check available signing slots. Use iloader to generate a pairing file for this device and import it into **StikDebug**. Verify the local loopback VPN and developer disk image are ready. Select **StikDebug** in Madeira. Skip built-in pairing.

For built-in JIT, tap **Check setup** first. For every method, tap **Enable JIT** in **Madeira**. Check **Paired**, **JIT** and **Memory+** separately. If JIT is off, check the Wi-Fi connection, pairing record, VPN, SideStore background service and developer disk image. Memory+ depends on signing. If it is off, start with a lightweight game. Large games may fail.

For Steam games that fail offline, check the game's details for **Can be played offline**. Launch the game online once to cache its license before attempting the first offline sign-in.

### Test gameplay and saves

With permission, import a Windows game the owner has the right to use. In **Files**, choose **On My iPhone** or **On My iPad**. Copy the entire game folder to `Madeira/wine/drive_c/Games/`, keeping the game in its own subfolder. In the Madeira library, tap **+** and select the main executable.

Connect the controller over Bluetooth before launching the game. Try **XInput** first. For older titles, try **XInput and DirectInput**. Fully exit and relaunch the game after changing modes. Test menus and combat separately. On older devices, start with lower graphics settings or 720p at 30 FPS where supported. Save in an empty slot, exit normally and reload the save. Disconnect the computer and try a cold start.

### Change a Steam game's language

**Game details → Steam → Game language** saves the preference. To install the files, tap **`Download in <language>`** under **Installed language**. For example, use **`Download in 繁體中文`** for Traditional Chinese. Wait for the download and verification to finish. Check that **Installed language** has changed before launching the game.

A per-game selection overrides the global setting. If a title offers Traditional Chinese but lacks Simplified Chinese, a global Simplified Chinese preference can fall back to English. Select **繁體中文** for that game and download its language pack. **Game details → Compatibility → Windows language** only changes Wine's code page and fonts. Steam language files require the separate download above.

## 5. Renew, update or move to another device

### Renew signing only

Record the current version, build, installation tool, signing team, earliest expiry and time zone. Save and exit. Check controller mappings as requested by the owner.

| Original tool | How to renew |
| --- | --- |
| SideStore | Connect the tunnel first, then refresh in **My Apps**. |
| AltStore | Refresh the existing app entry. |
| Sideloadly | Use the original account and refresh feature. |
| Xcode | Keep the same team, bundle identifier and signing project. |

If renewal would force an upgrade, uninstall or team change, stop and explain why. Check that the version, build and controller mappings are unchanged, the earliest expiry has moved forward and Madeira still opens. Free signing usually lasts about seven days. Plan the next refresh using the actual expiry. Mark the date as unverified if it is unavailable. **Stop here for a renewal.**

### Update in place

Agree on the backup scope first. If the owner declines a full copy, save or compare only the requested settings. Hashes alone cannot restore files. Check the target game's entry in `madeira-library.json` and the game's own input files.

For Shin Sangokumusou 4 Special, look for `inputmap1.dat`, `inputmap2.dat` and `Savedata/save.dat` under `wine/drive_c/users/<game user>/Documents/KOEI/Shin Sangokumusou 4 Special/`. Keep the existing input mode and the owner's mappings.

Check the target release using section 2. Update in place with the same tool, signing team and bundle identifier. Do not uninstall on failure. After updating, check settings, expiry, JIT and loading a save.

### Move to another device

Keep the original device intact until the destination passes its checks. Set up signing and pairing for the new device, import games again and restore only verified saves and settings. Preserve other games and newer progress. Never reuse the original device's pairing file.

## 6. Report the outcome

Open with what works and the next necessary action. Summarize the model, OS and Madeira versions, installation tool, signing expiry, launch, pairing, JIT, Memory+, input and loading a save after a restart. Mark each item **Passed**, **Failed**, **Blocked**, **Unverified** or **Not applicable** according to the evidence. For a failure, report the first failed step and the redacted error. Keep results from simulations, file checks and other devices separate from this device's results.
