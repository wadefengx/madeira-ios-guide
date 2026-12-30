# 06 · Set up an Xbox controller

[Home](../../README.en.md) · [Shin Sangokumusou 4 Special example](../examples/dw4-controller.md)

Press the controller's pairing button until the indicator flashes. In **Settings → Bluetooth**, select **Xbox Wireless Controller**. Confirm that it shows as connected before opening Madeira. Check that the OS recognizes the controller before troubleshooting the game.

1. Try **XInput** in the game's controller settings in Madeira. For older games, try **XInput and DirectInput**. Exit and relaunch the game after switching modes. Change one setting at a time.
2. If the controller works in the OS but the game ignores it, use the on-screen keyboard to open the game's own controller settings. Bind one direction and one face button manually. For keyboard-only games, choose keyboard and mouse mode in Madeira and map the buttons to the keys the game uses.
3. Test menu confirmation, back, movement, a single press, a long press and release separately. Exit normally and relaunch to check that the bindings were saved. Before an update, use the [controller checklist](../skills/madeira-ipad/references/update.md) to preserve both Madeira's settings and the game's own mappings.

## Device test on December 29, 2026

The owner confirmed basic play in *Shin Sangokumusou 4 Special* on an iPhone 18 Pro Max running iOS 27.3.1 and Madeira 0.3.30 build 330 with an Xbox Wireless Controller. The `[pad-auto]` log showed that Madeira selected XInput and received A, B and left-stick input.

The `controllerMode` field in a library entry alone can't tell you which mode was active for that session. Check the launch log and actual input on the device. If the controls already work, leave the settings in place.
