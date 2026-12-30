# 02 · Install Madeira from a Mac

> [Check your OS](00-compatibility.md) first. These steps cover iOS and iPadOS 26 and 27. On 18.x, use the [experimental external StikDebug setup](10-ios-18.md). On 17.x or earlier, stop before installing 0.3.30. Keep your current OS.

[Preparation and installation options](01-preparation.md) · [Upstream screenshots](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/01-install-madeira.md)

## Start with SideStore

If you don't have LocalDevVPN, select macOS on the [SideStore prerequisites page](https://docs.sidestore.io/docs/installation/prerequisites) and install iloader. Follow [the setup steps](01-preparation.md) in order. Import the WireGuard configuration, install SideStore, enable the tunnel and EMProxy, then check that SideStore can refresh itself. Install Madeira through **Sources** and continue to [pairing and JIT](04-jit-and-vpn.md).

## Install an IPA directly with an existing VPN setup

1. Download the macOS version of [Sideloadly](https://sideloadly.io/) and follow the installer prompts. Connect and unlock your device. Verify its name in Finder.
2. Under **Assets** on the [official release page](https://github.com/willfaust/Madeira/releases/latest), download the matching `Madeira-<version>.ipa`. Skip the source ZIP. The [Mac launcher](../../tools/mac/Madeira.command) offers a verified download of the latest stable release under option 3. For a manual check, type `shasum -a 256` in Terminal, add a space, drag in the file and press Return. Compare the output with the SHA-256 digest for that exact release.
3. In Sideloadly, check **iDevice**, drag in the IPA, choose development signing and enter your own Apple Account. Click **Start** and handle your password and two-factor authentication yourself. If prompted about extensions, keep **JITHelper** and **MemoryHost**. If you're unsure, stop and check [troubleshooting](08-troubleshooting.md).
4. Check for the Madeira icon on your Home Screen. Follow [First launch](01-preparation.md#first-launch), then [set up JIT](04-jit-and-vpn.md). If developer services are unreachable, save the error code and avoid repeated password submissions.

## If you already use Xcode

Check your team in **Xcode → Settings → Accounts** and your device in **Window → Devices and Simulators**. If all you have is the original IPA, use one of the installation tools above.

If you have your own project and signing materials, follow the [signing checklist](../skills/madeira-ipad/references/update.md) and [development signing troubleshooting guide](../skills/madeira-ipad/references/troubleshooting.md). Deploy a verified `.app` signed by your own team. Never reuse someone else's certificates, pairing files or hard-coded identifiers.
