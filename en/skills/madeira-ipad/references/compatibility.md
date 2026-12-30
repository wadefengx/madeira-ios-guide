# Check compatibility while keeping the current OS

Ask whether the owner wants to keep the installed version, renew signing, try a new install or move to another device. In **Settings → General → About**, check the model name and full OS version. Confirm the Madeira version, build number and installation source. Collect no serial numbers, UDIDs, account details or pairing files. Installing software or changing the OS requires explicit authorization. Preserve working installations. **Avoid OS upgrades, restores and uninstalls as troubleshooting steps.** For renewal only, go to [refreshing the same build](update.md) and skip the installation and pairing steps below.

## Choose the right path first

These instructions apply to the [Madeira 0.3.30 installation guide](https://github.com/willfaust/Madeira/tree/v0.3.30#install) and its IPA. OS means iOS or iPadOS. For any other version, inspect the corresponding release tag and actual package first.

| OS | Next step |
| --- | --- |
| 17.x and earlier | Stop installing 0.3.30. The main app requires at least 18.0 even if an external debugger supports 17.4. Keep the current app. |
| 18.x | Outside the official installation guide. Attempt the external method below only if the owner accepts the experiment and existing data can be preserved. For a compatibility question alone, stop here and explain the result. |
| 26.x | Meets the published OS requirement. Use this device's pairing file for built-in JIT. |
| 27.x | Meets the published OS requirement. Prefer in-app pairing when available. Otherwise use this device's pairing file. |
| Other, unknown or inconsistent with the model | Preserve the current setup. Verify the input, release and manufacturer's supported models before continuing. |

## Experimental procedure for 18.x

1. **Check the existing setup.** Record the installed version, signing expiry, game folders and save status. Limit work on a working installation to requested checks or a same-version refresh. Stop before overwriting anything unless data can be preserved. On a fresh device, check that the signing tool, VPN and external debugger support the exact OS point release and that enough free signing slots remain. Leave other apps in place.
2. **Verify the IPA.** Download `Madeira-0.3.30.ipa` from [the pinned official release](https://github.com/willfaust/Madeira/releases/tag/v0.3.30) and check SHA-256. Avoid sources that automatically select the latest build. In SideStore, tap **My Apps → +** and select the verified local file, or drag it into Sideloadly. Stop if the version cannot be pinned. The main app requires 18.0. JITHelper requires 26.0. Preserve debugging entitlements with development signing and use the original installation tool. If the tool or OS rejects an extension, record the component, exact error code and failing step, then stop. Do not change minimum OS fields or strip all extensions. If already installed, simply check whether the library opens.
3. **Pair externally.** Verify the current distribution method and OS requirements in the [official StikDebug repository](https://github.com/StikDebug/StikDebug). Use iloader on a trusted computer and follow the [pairing instructions](https://github.com/StikDebug/StikDebug/blob/main/PAIRING.md) for this device. Transfer the file privately to the same device and import it in StikDebug. Never use another person's record. **Pair with Madeira** belongs to OS 27.
4. **Connect and enable JIT.** Join Wi-Fi. Use the existing LocalDevVPN connection if available. Otherwise configure SideStore 0.7.0+ and EMProxy using [Madeira's WireGuard guide](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/16-jit-with-wireguard.md). Keep SideStore running in the background. Verify the loopback connection and developer disk image required by the installed StikDebug version. Use one VPN at a time. In **Madeira → Settings → JIT**, explicitly choose **StikDebug**. Tap **Enable JIT** in **Madeira** and return to the app. Launching from StikDebug's list alone is insufficient. Stop unless JIT shows as enabled.
5. **Test a lightweight game.** Record Memory+ as On or Off. Use a small game the owner has the right to play. Check the title screen, graphics, audio, input, saving and reloading after a restart. Use a new save slot. Disconnect the computer and test a cold start before drawing conclusions about independent use. If the test fails, distinguish installation rejection, immediate crash, JIT attachment failure, graphics initialization failure and memory pressure.

See [Madeira's built-in check](https://github.com/willfaust/Madeira/blob/v0.3.30/app/Madeira/JITBuiltInHost.swift#L53-L55), [18.x troubleshooting guidance](https://github.com/willfaust/Madeira/blob/v0.3.30/app/Madeira/JITSetup.swift#L1023-L1045) and the [JIT protocol](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md). StikDebug itself supports 18.x. The full combination remains unverified on 18.x. Always report the last step that passed.
