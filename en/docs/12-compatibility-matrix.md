# 12 · Device and game compatibility

[Compatibility check](00-compatibility.md) · [Experimental setup for 18.x](10-ios-18.md)

| Device and OS | Madeira | Evidence so far | Still unverified |
| --- | --- | --- | --- |
| iPhone 13 / 18.6 | 0.3.30 | A15. Sample input for the compatibility tool. External StikDebug is a candidate. | All device tests, from installation to loading a save |
| iPhone XR or XS / 18.x | 0.3.30 | Absent from Apple's iOS 26 support list. Keep the 18.x setup. | Device testing, graphics and memory |
| iPad 7 (iPad7,11 or iPad7,12) / 18.x | 0.3.30 | A10. Included on Apple's iPadOS 18 list and absent from the iPadOS 26 list. | Installation, JIT and a lightweight game |
| iPad mini 5 (iPad11,1 or iPad11,2) / 18.x | 0.3.30 | A12. Use the external method if the device runs 18.x. | End-to-end device testing |
| iPhone or iPad / 26.x | 0.3.30 | Meets the official OS requirement. Use a pairing file. | Individual models and games |
| iPad mini 8 (iPad19,1) / 27.3 | 0.3.6 | The owner confirmed native Xbox controller input in *Shin Sangokumusou 4 Special*. | Other versions need separate tests. |
| Same iPad mini 8 / 27.3 | 0.3.30 | In-place upgrades from 0.3.6 to 0.3.23 and then 0.3.30. The app launched and all six file hashes matched. | JIT, controller operation and gameplay on the newer build |
| iPhone 18 Pro Max / 27.3.1 | 0.3.30 build 330 | First install with free development signing and an existing LocalDevVPN 1.3.0 setup. The owner confirmed basic play. See the test notes below. | Full battles and results, saving and loading, control changes across launches, long sessions, cold launch after reboot, Airplane Mode with the tunnel initially disconnected, fully offline Steam launch and an offline hotspot |

## iPhone 18 Pro Max test notes

- **Connection.** JIT loopback failed on cellular alone. After the phone joined a Wi-Fi network, JIT worked.
- **Migration and controls.** The current *Shin Sangokumusou 4 Special* game folder, player 1 and 2 mappings and saves were copied from the iPad without changing the source. Hashes matched on readback. The log reached `game shown (present)` with a 60 Hz window. XInput received A, B and left-stick input.
- **Offline behavior.** The 13:08 log showed that the LocalDevVPN tunnel stayed connected in Airplane Mode without internet access. After reopening Madeira, tapping **Play** enabled JIT automatically and started *Shin Sangokumusou 4 Special*. The 12:26 and 12:59 launches of *Ultimate Ninja STORM 4* logged `[dock-offline]` and offline verification while the phone was online. A fully offline Steam launch still needs testing.

Apple's lists for [iPadOS 18](https://support.apple.com/en-vn/104986), [iPadOS 26](https://support.apple.com/en-au/guide/ipad/ipad213a25b2/26/ipados/26) and [iOS 26](https://support.apple.com/guide/iphone/iphone-models-compatible-with-ios-26-iphe3fa5df43/26) cover OS support. Game compatibility needs separate tests.

## Record a new test

Keep new results in the device owner's private folder. Record the date, device model, OS, Madeira version, game and version, signing tool, pairing method, JIT, Memory+, title screen, playable scene, controller, saving, loading after a cold launch and the first error.

Mark each item **passed**, **failed**, **blocked**, **unverified** or **not applicable**. Remove personal information before sharing.
