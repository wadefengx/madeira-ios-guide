# 07 · Renew a signature or update Madeira

> **The renewal steps below apply to all installed versions, including on 18.x.** For renewal only, follow the first section and stop. Keep the app version, JIT configuration and pairing unchanged. Run the [compatibility check](00-compatibility.md) if you want to change versions. Skip the standard upgrade procedure below on 18.x.

[Home](../../README.en.md) · [Detailed checklist](../skills/madeira-ipad/references/update.md)

## Renew without changing versions

Record the installation tool, current version, earliest expiry time and time zone. Free development signing usually lasts about seven days. Aim to renew two days before expiry. Check the controls first and ask the owner which files, if any, to back up.

- **SideStore or AltStore.** For SideStore, connect the local tunnel and keep EMProxy running. Open **My Apps**, find Madeira and refresh it. Check whether the store app itself needs a refresh.
- **Sideloadly.** Use its refresh feature with the original account and app identifier.
- **Xcode.** Request matching provisioning profiles for this device from the original team and deploy through the original signing process.

If the tool would force an upgrade, stop and confirm before proceeding. After renewal, compare the version, build number and controller mappings. Read the dates again to confirm that the earliest expiry moved forward. If the date is unavailable, record it as **unverified**. A toggle alone can't confirm renewal.

## Upgrade to a different version

Save and quit normally. Ask the owner whether to make a full backup, save only the mappings, check files without copying them or postpone the upgrade. Skip copying the entire game library unless a full backup is needed.

Use the original tool to check the [latest stable release](https://github.com/willfaust/Madeira/releases/latest). Verify its version, minimum OS, extensions and source. Update the existing store entry, or sign the replacement IPA the same way and install it in place. Keep the same team and app identifier. Stop if prompted to uninstall, if you see an unfamiliar team or if a duplicate icon appears.

## Check the controls and saves

Check the game's controller mode and mappings in `madeira-library.json`, then check the game's own input files. The [helper tools](../tools/README.md) can compare selected files. A hash alone can't restore a file. When moving to another device, merge only the relevant entry and leave the rest of the library intact.

Compare settings and saves after installation and before the first launch. Then check the version, expiry dates, app launch, JIT, controller input and loading a save. If the app won't open because the signature expired, try an in-place refresh with the original tool first. Keep the app installed.
