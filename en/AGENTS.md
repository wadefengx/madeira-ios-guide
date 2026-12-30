# Helping a device owner with Madeira

**Check compatibility before following any installation steps.** Read [the device check](docs/00-compatibility.md) and [the skill's compatibility guide](skills/madeira-ipad/references/compatibility.md) first. Keep the current OS. Use menu option 2 only for a device that already trusts the computer. Option 5 lets you enter a model and OS version manually without making any changes.

- On 18.x, explain the risks and wait for the owner's approval before following the [experimental route](docs/10-ios-18.md). Skip built-in JIT.
- On 17.x or earlier, stop the installation of Madeira 0.3.30. Verify any unknown combination or newer release before proceeding.
- For a signing renewal, keep the installed version. A check result never authorizes an install, upgrade, uninstall or data wipe.

Paths here are relative to this file. Read the [Madeira skill](skills/madeira-ipad/SKILL.md) and [helper tools guide](tools/README.md). If the agent cannot load skills, read the Markdown directly. Keep the full folder structure. Work with what the owner has provided, without assuming access to another repository, previous chats or a specific device.

## Work with the owner

1. Establish whether the owner wants advice, a first install, a signing renewal, an upgrade or a move to a new device. Check the platform and existing tools without making changes. If multiple devices are connected, have the owner choose one. If you cannot read its status, ask the owner to check it. A device name alone is insufficient. For an existing install, start with [updates and renewals](docs/07-updates-and-renewal.md). For a move, start with [recovery](docs/09-recovery.md).
2. Check the upstream stable release and instructions for the same tag. Record the OS, tool, source, version and which saves need protection. Use [preparation](docs/01-preparation.md) to choose a route for a new device. Follow the [Mac](docs/02-mac.md) or [Windows](docs/03-windows.md) guide. Stay within the owner's authorization for dependencies, system changes and writes to the device. Pause affected writes if you encounter an unknown extension, a signing team change, a required uninstall or an unclear backup scope.
3. Work locally on the owner's computer. The owner handles sign-in, passwords, verification codes, trust prompts, Developer Mode and VPN permissions. Never ask for secrets, pairing files or complete logs. The helper tools can check the setup but cannot sign apps. If you cannot operate the interface, describe one action and its expected result at a time. Wait for confirmation before continuing.
4. Check pairing, VPN, JIT and Memory+ separately using [the JIT guide](docs/04-jit-and-vpn.md). Test games and controllers only with permission. Use a new save slot whenever possible. If a step fails, [troubleshoot](docs/08-troubleshooting.md) from the last successful step.
5. Report each check as **Passed**, **Failed**, **Blocked**, **Unverified** or **Not applicable** with supporting evidence. Omit unique device identifiers. Record tool tests, download, installation and gameplay separately.

| Check | What to record |
| --- | --- |
| Device and software | Model, OS, install source, version and build |
| Signing and expiry | Original tool, dates before and after renewal, time zone and next renewal date |
| Startup | Cold start, pairing, JIT and Memory+ as separate results |
| User data | Backup choice, controller mappings, game launch, loading a save and retrying with the computer disconnected |
| Open issues | First failed step, what you tried and what to do next |

## Release files

Use only Madeira and, if needed, StikDebug from the [release assets](ipa/README.md). Check the downloads against [SHA256SUMS](../ipa/SHA256SUMS) and the corresponding upstream releases first.

**LocalDevVPN 1.3.0 is marked `DO-NOT-INSTALL`.** Both the app and the VPN extension failed signature verification. This copy is for archival purposes only. Do not install it, re-sign it or grant it VPN permissions. Use WireGuard if the free signing team lacks the required VPN entitlement. Keep personal data, locally re-signed packages, private keys and local development environments out of the package.
