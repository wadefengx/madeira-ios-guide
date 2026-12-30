# Downloads and checksums

[English guide](../../README.en.md) · [Device check](../docs/00-compatibility.md) · [Guide release](https://github.com/wadefengx/madeira-ios-guide/releases/tag/madeira-0.3.30) · [SHA256SUMS](../../ipa/SHA256SUMS)

For a [signature renewal](../docs/07-updates-and-renewal.md), keep the installed version and use the original signing tool. For a first install, check your OS before downloading. The repository's source ZIP contains the checksum list only in the `ipa/` directory. The actual installers are release attachments.

> [!WARNING]
> **Do not install, re-sign or grant VPN access to the LocalDevVPN 1.3.0 archive marked `DO-NOT-INSTALL`.** Both the app and the VPN extension failed signature verification.

## Choose your files

| File | Upstream release | When to use it |
| --- | --- | --- |
| [Madeira-0.3.30.ipa](https://github.com/wadefengx/madeira-ios-guide/releases/download/madeira-0.3.30/Madeira-0.3.30.ipa) | [Madeira 0.3.30](https://github.com/willfaust/Madeira/releases/tag/v0.3.30), build 330 | Main app. Upstream specifies iOS or iPadOS 26 and later. Read the [experimental 18.x notes](../docs/10-ios-18.md) separately. |
| [StikDebug-3.4.0.ipa](https://github.com/wadefengx/madeira-ios-guide/releases/download/madeira-0.3.30/StikDebug-3.4.0.ipa) | [StikDebug 3.4.0](https://github.com/StikDebug/StikDebug/releases/tag/3.4.0) | Optional, for external JIT only. The 17.4 minimum applies to StikDebug alone. |

## Verify the download

Save the files next to [SHA256SUMS](../../ipa/SHA256SUMS) in the **repository's top-level `ipa/` folder**. Open a terminal there.

- On macOS, if you have both files, run `shasum -a 256 -c SHA256SUMS`. Both lines should end in `OK`. For one file, run `shasum -a 256 *.ipa`.
- In Windows PowerShell, run `Get-FileHash -Algorithm SHA256 -Path .\*.ipa`.

Compare each hash with the list and the corresponding upstream release. Stop if either differs. For a newer version use that version's published digest.

The main executables in the two upstream packages come unsigned. Select the verified local IPA in **SideStore → My Apps → +** or in your desktop signing tool. Use one route per app. Even with a local file, account verification and initial pairing may require an internet connection.

## Identify the rejected archive

The [release](https://github.com/wadefengx/madeira-ios-guide/releases/tag/madeira-0.3.30) retains a user-supplied file with a warning prefix added to its name. Its contents are unchanged. The digest below identifies this particular copy only. It provides no assurance about its origin or safety and is excluded from the two-file checklist.

- File `DO-NOT-INSTALL-com.jkcoxson.LocalDevVPN_1.3.0_und3fined.ipa`
- SHA-256 `812245542a367730c16ebb179fe1b6fb477a13d37e78d6645f084025cb4a4571`

According to the [developer's instructions](https://github.com/jkcoxson/LocalDevVPN#download), previous App Store users can check their purchase history. Building or sideloading LocalDevVPN requires a paid developer account with the VPN entitlement. If you have a free account and no working installation, see [SideStore and WireGuard](../docs/01-preparation.md).
