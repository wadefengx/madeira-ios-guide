# Choose between renewal, an update and migration

For renewal only, skip pairing and installation and follow **Renew the current version** below. Before changing versions, check [OS compatibility](compatibility.md). On 18.x, prioritize keeping the existing OS and a working build.

[First installation](../SKILL.md) · [Recovery and troubleshooting](troubleshooting.md) · [Shin Sangokumusou 4 Special controls](dw4.md)

| Situation | Action | How to verify |
| --- | --- | --- |
| Extend signing only | Use the original tool, signing team and bundle ID. Follow the renewal steps below. | The earliest expiry moves later. The version, build and controls stay the same. The app reopens. |
| Older build installed | Check the [stable release](https://github.com/willfaust/Madeira/releases/latest), compare version and build, then update in place. | The expected version opens with data and controls intact. |
| New device or app missing after a restore | Look for the old app container or a backup before following the first-install steps. | Pair on the target device, enable JIT, import the game and load a save. |
| New computer, same device | Check that the original tool, team and bundle ID can still be used. | Keep the existing installation until the setup is confirmed. |

## Renew the current version

Record the version, build, earliest expiry and time zone. Save and quit the game, check both layers of controller settings, and copy only the data the owner wants backed up. With SideStore, connect the local tunnel, keep EMProxy running and refresh in **My Apps**. For other tools use their original refresh procedure. If the tool requires an upgrade, uninstall or signing team change, stop and explain the impact first.

After refreshing, check the version, build, bindings and each expiry. Make sure the earliest expiry has actually moved later. Reopen the app. Mark any unreadable item as unverified.

## Update on the same device

1. Record the model, OS, installation tool, current version, signing team, bundle ID and expiry. Exit the game, wait for sync to finish and close Madeira. If several devices are connected, identify the target with read-only checks.
2. Respect the owner's data retention choices. For recovery, make a [separate backup](troubleshooting.md#backup) first. If the owner declined a full computer backup, skip copying the library in bulk. Hashes alone cannot restore files. For control migration, save both layers below to the owner's chosen location.
3. Update the existing app with its original tool. For manual downloads, get the corresponding official IPA and verify the release digest, minimum OS, extension list and build number. Stop and investigate any request to uninstall, switch teams or remove all extensions. If both version and build already match, skip installation and renew only if needed.
4. Before first launch, check the version and key files. If the tool cannot read the container, record that gap and check each item in-game. On first launch, verify the library and paths. Connect the controller before starting the game and test menus, combat and loading an existing save. Exit completely, disconnect the computer and repeat. Report update, renewal, JIT, Memory+ and loading a save separately.

## Check both layers of Shin Sangokumusou 4 Special controls

Paths are relative to Madeira's `Documents` folder. The table describes the iPad mini 8 case. Locate the actual user folder and library entry on other installations.

| Data | Location and checks |
| --- | --- |
| Madeira controller settings | Check `controllerMode`, `controllerBinds` and `padAssist` in the game's entry in `madeira-library.json`. The native setup uses `dinput`. Keep that value even if keyboard bindings remain. |
| In-game bindings | `inputmap1.dat` and `inputmap2.dat` under `wine/drive_c/users/mobile/Documents/KOEI/Shin Sangokumusou 4 Special/` |
| Three other files | `Savedata/save.dat` under the same game folder, plus `madeira.cfg` and `wine/drive_c/App/Shin Sangokumusou 4 Special.exe` under Madeira's `Documents` |

Check all six items before and after an in-place update. When moving devices, merge only the target game's settings and select its executable again on the destination. Preserve other games, other players' bindings and newer saves. Confirm the game version and mapping format are compatible. On the target, test A to confirm and B to go back in menus, then A to jump and B for Musou in combat. Copying bindings alone may omit custom behavior from the old device.

## Development signing checklist for Mac

- In Xcode, verify trust and Developer Mode on the target. The owner selects their own development team. Generate development provisioning profiles for the main app and each required extension that cover this device. Check the device list for a new device even with the same team. If there is no signing project, use the original installer from the main guide.
- Check the bundle IDs, team prefixes, development certificate, debugging entitlement and available memory entitlements for the app and extensions. Sign nested libraries and frameworks first, extensions next and the main app last. Run `codesign --verify --deep --strict "$SIGNED_APP"` on the newly signed `.app`. Verify launch on the device separately.
- The IPA includes MadeiraTunnel starting in 0.3.23. The tested setup for 0.3.23 build 323 and 0.3.30 build 330 used external LocalDevVPN and retained JITHelper and MemoryHost. The existing three profiles did not cover MadeiraTunnel. In that case only, after checking the ID, version and packet-tunnel type, the extension was moved out of a temporary copy. Never apply this procedure to an unknown extension or an installation that needs the built-in tunnel.
- Free signing typically lasts about seven days. Act before the actual earliest expiry. If the tool reports success but the date stays the same, check for reuse of old provisioning profiles. Preserve existing signatures and caches. Leave certificates in place. The built-in refresh toggle alone cannot confirm renewal. Record the old and new dates, time zone and unverified items.
