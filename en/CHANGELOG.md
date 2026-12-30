# Release notes and test history

[English guide](../README.en.md) · [中文](../CHANGELOG.md)

## 2026-12-30 · English edition

- Added the English walkthroughs, quick start, assistant prompts, both skill formats, download notes and an [iPad mini example for Naruto Storm 4](../README.en.md#playing-naruto-storm-4-on-an-ipad-mini).
- The [optional tools](tools/README.md) now accept `--lang en`. Chinese remains the default. The guide still uses Madeira 0.3.30 build 330 as its reference release.

## 2026-12-29 · Wi-Fi, JIT and offline play

- On the reference iPhone, LocalDevVPN loopback failed on cellular alone or with Wi-Fi enabled but unassociated. Joining Wi-Fi restored it. Local loopback can work without internet access. At 13:08, the existing tunnel stayed connected in Airplane Mode. After relaunching Madeira, **Play** enabled JIT and opened *Shin Sangokumusou 4 Special*. Starting a disconnected tunnel in Airplane Mode remains unverified on this phone.
- **Play** can trigger JIT automatically (`[jit-on-play]`). JIT can stay active in the same Madeira process after disconnecting. By default one process runs one Wine session. To switch games, fully quit and reopen Madeira, then enable JIT again.
- Steam offline play requires saved offline credentials. Look for **Can be played offline**. The 12:26 and 12:59 *Ultimate Ninja STORM 4* logs recorded `[dock-offline]` and offline verification during connected launches. A fully offline launch remains untested.
- An offline travel router or another device's hotspot could provide Wi-Fi association. This still needs testing on the reference phone. Avoid apps claiming to create a fake Wi-Fi network on a stock iPhone.

See [JIT and VPN](docs/04-jit-and-vpn.md), [troubleshooting](docs/08-troubleshooting.md) and the [test matrix](docs/12-compatibility-matrix.md).

## 2026-12-29 · First iPhone gameplay test

On an iPhone 18 Pro Max running iOS 27.3.1, Madeira 0.3.30 build 330 launched with free development signing. The phone already had a working LocalDevVPN 1.3.0 installation. Free signing does not grant the VPN entitlement. For a new setup see [SideStore and WireGuard](docs/01-preparation.md).

After copying the game, bindings and saves without modifying the source iPad, the owner confirmed basic play. Logs showed a presented frame, a 60 Hz window and [XInput](docs/06-controllers.md) activity from A, B and the left stick. Full battles, results, manual save and load, endurance, an offline cold start and renewal were outside that test.

## 2026-12-29 · Steam language packs

Selecting **Game language** stores a preference. Use **Download in …**, confirm **Installed language**, then launch. On 0.3.30 build 330, *NARUTO SHIPPUDEN: Ultimate Ninja STORM 4* fell back to English when Simplified Chinese was selected. Downloading the available Traditional Chinese pack worked. [Game language](docs/05-games.md) is separate from Windows code pages and fonts.

## 2026-12-28 · Downloads and the 0.3.30 baseline

- The [LocalDevVPN 1.3.0 archive](ipa/README.md) failed both signature checks. It is labeled `DO-NOT-INSTALL`. Never install or re-sign it or grant VPN access. The two upstream IPA files and their checksum list stayed unchanged.
- Updated the docs, skills and menu option 6 to Madeira 0.3.30 build 330. The older 0.3.23 IPA is no longer included. Download Madeira and optional StikDebug from the release attachments. The copies in that release were checked without installing them or enabling a VPN.
- Minimum OS metadata stayed at 18.0 for the app, 26.0 for JITHelper and 27.2 for DXMTNative. The entitlement and extension layout matched 0.3.23. External StikDebug on 18.x remains experimental. Upstream now describes LocalDevVPN for that setup and mentions Levada 0.2.2, an unsigned beta with unverified sign-in.
- The iPad mini 8 upgraded in place from 0.3.23. The app opened and six file hashes matched. That upgrade check did not exercise JIT, controller input or combat.
- Added the offline model table, device and IPA checks, USB routing, pinned download and [performance guidance](docs/11-performance.md) for older devices.

## 2026-12-28 · First edition

The first Chinese edition covered 0.3.23 build 323, assisted setup, standalone skills, tools and examples. A Mac development-signing setup with LocalDevVPN on one iPad mini 8 passed an in-place upgrade from 0.3.6, renewal, launch and six file comparisons. Controller tests came from the older build.

The repository contains no personal signing project. Initial installation on a new device or Windows PC, WireGuard, automatic renewal, migration and gameplay on the new build still needed separate checks at that point.
