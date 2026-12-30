# 04 · Set up JIT and the local connection

> **Do not install the LocalDevVPN 1.3.0 archive marked `DO-NOT-INSTALL` in this project's release.** Both the app and the VPN extension failed signature verification. Keep it for archival purposes only. Never re-sign it or grant it VPN access.

> [Check your OS](00-compatibility.md) first. These steps cover iOS and iPadOS 26 and 27. On 18.x, use the [experimental external StikDebug setup](10-ios-18.md). On 17.x or earlier, stop before installing 0.3.30. Keep your current OS.

[Home](../../README.en.md) · [Upstream JIT guide](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md) · [WireGuard walkthrough](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/16-jit-with-wireguard.md)

Madeira uses just-in-time compilation (JIT) to run game code. You may need to enable it again each time you fully quit the app.

## 1. Pair this device

In Madeira, go to **Settings → JIT** and select **Built-in StikJIT**. If you choose **Automatic** and StikDebug is installed, Madeira may use StikDebug.

- **On 27 or later, if in-app pairing is available**, turn on Wi-Fi and allow local network access. Tap **JIT setup → Pair in Madeira**, then open **Settings → Privacy & Security → Developer Mode → Pair with Madeira** on your device. Enter the code from the notification as prompted. Return to Madeira and check for **Paired**.
- **On 26, or if that option is missing**, use a trusted computer and follow the [pairing file guide](https://github.com/StikDebug/StikDebug-Guide/blob/main/pairing_file.md) to generate a file for this device. Choose **JIT setup → Import pairing file**. Keep the file private, including when working with an agent. If you chose external StikDebug, import the file into StikDebug.

## 2. Establish the local connection

### If you already use LocalDevVPN

Check which network the phone is actually using. The upstream guide reports that LocalDevVPN has been delisted. If you already have a working installation, you can connect it directly.

- **Cellular only, or Wi-Fi on but disconnected.** The JIT loopback connection can fail even when LocalDevVPN says it's connected. Look for `uses cell`, a timeout or a connection refusal at `10.7.0.1:49152`. Join a Wi-Fi network first. That network can be offline. See [LocalDevVPN issue 31](https://github.com/jkcoxson/LocalDevVPN/issues/31) and the [upstream cellular notes](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/JIT.md#localdevvpn-cellular-data-and-the-madeira-jit-shortcut).
- **Airplane Mode or no network.** If the tunnel is already connected, loopback can keep working. You may be able to reopen Madeira and tap **Play** to enable JIT automatically. You can't establish a fresh tunnel in Airplane Mode. Turn it off and join a Wi-Fi network, or connect the tunnel before going offline. Upstream also suggests briefly enabling cellular data to connect LocalDevVPN and then turning data off. This guide hasn't verified that method.
- **No Wi-Fi nearby.** An offline travel router, another phone's hotspot or a computer sharing an independent upstream connection can provide a real Wi-Fi network. An ordinary app on a stock iPhone can't simulate a local Wi-Fi interface. See [offline Wi-Fi options](../skills/madeira-ipad/references/troubleshooting.md#offline-wifi).

Madeira runs one Wine session per process by default. To switch games, swipe up to quit Madeira, reopen it and enable JIT again.

**Play can enable JIT automatically.** If you didn't tap **Enable JIT** manually, check the log before concluding that JIT was off. Look for `[jit-on-play] JIT is not on: enabling it, then starting the game`, followed by `[jit-loopback] reachable ...` and `[OK] JIT enabled...`.

### If you use SideStore and WireGuard

On a new device, use Wi-Fi and [SideStore 0.7.0 or later](01-preparation.md). If you've already verified that SideStore can refresh itself, leave the tunnel connected and SideStore running in the background. Skip to step 3.

If SideStore is already installed but you haven't imported a configuration yet, follow these steps once.

1. Install [WireGuard](https://apps.apple.com/us/app/wireguard/id1441195209). In **SideStore → Settings → User Customizations**, tap **Export WireGuard Config** and share it with WireGuard. The owner should approve VPN access.
2. In the same SideStore settings, enable **EMProxy (WireGuard) Server**. Tap **Restart Now**, reopen SideStore and leave it running in the background.
3. Turn on the SideStore tunnel in WireGuard. If it fails, check Wi-Fi and other VPNs for conflicts. Then try **SideStore → Settings → Developer Options → Start EMProxy**. Leave managed work VPNs alone unless you have permission to change them.

## 3. Verify JIT

Return to Madeira. For built-in JIT, tap **Check setup** and wait for the matching developer disk image to be ready. Tap **Enable JIT**. If you're using the external method, start it from Madeira as well.

When JIT turns green, [import your game](05-games.md). Record **Memory+** separately. Some larger games may run into limits if it's off.

If JIT stops working after a cold launch, check the network and enable JIT again. **Play** from the library can do this automatically. Prepare Steam offline sign-in separately. For failures, see [troubleshooting](08-troubleshooting.md).
