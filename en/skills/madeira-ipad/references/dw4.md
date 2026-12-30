# Xbox controls for Shin Sangokumusou 4 Special on PC

[Installation](../SKILL.md) · [Backup and troubleshooting](troubleshooting.md) · [Check controls before and after updates](update.md)

This case uses the Traditional Chinese PC release. The game supports **native controller bindings** in its settings. The test device also had a separately modified executable that changed **A/B in menus only** and saved bindings when leaving the button list. Installing Madeira or copying secondary bindings alone will not reproduce those changes. This package includes no game, patch or save.

## Set up the controller

1. Choose `Shin Sangokumusou 4 Special.exe` from the complete game folder. Connect the Xbox controller, select **XInput and DirectInput**, then start the game. Restart the game if you changed modes while it was running.
2. If the D-pad initially does nothing, open **Keyboard** from Madeira's session menu. Use the arrow keys, Enter and Esc to reach **Settings → Controller Settings → 1P → Button Settings** (`設定 → 控制器設定 → 1P → 按鈕設定`).
3. Select an empty slot in **Secondary settings** (`副設定`) on the right. Press Enter. When it flashes, press the desired button once or move the stick once, then release it to center. Start with one direction and one face button. **J1** means the slot received controller input. If a keyboard letter appears, check Madeira's input mode.
4. If automatic setup fails (`自動設定失敗`), bind manually. Follow the on-screen Tab prompt to clear a single slot. Preserve the rest of the table. F12 shortcuts and button numbers from other games in the series may differ.
5. Back out one level. In the original release, exit through the game's own quit menu. Relaunch and verify both the settings and actual actions. Force-quitting Madeira may skip the save. Even with the modified executable, leave the button list first.

## Player 1 secondary bindings on the test device

| Action | In-game display | Xbox input |
| --- | --- | --- |
| Left, right | J1 Axis 1−, Axis 1+ | Left stick left, right |
| Forward, back | J1 Axis 2−, Axis 2+ | Left stick up, down |
| Normal attack, charge attack | J1 B3, B4 | X, Y |
| Musou attack, jump | J1 B2, B1 | B, A |
| Guard | J1 B5 | LB |
| Bow attack, show names and health | J1 Axis 3+, Axis 3− | Press each trigger separately and check the signs on the device |
| Switch map, Musou Rage | J1 B6, B10 | RB, press the right stick |
| Bodyguard orders, pause | Unassigned, J1 B8 | Leave blank, Menu |

Keep the primary keyboard bindings intact. Drivers may change axis and button numbers. Map by observed action. Test the earlier keyboard setup's rapid-fire X separately from native controller input.

## Trace a save problem

Look under Madeira's `wine/drive_c/users/<user>/Documents/KOEI/Shin Sangokumusou 4 Special/` for `inputmap1.dat`, `inputmap2.dat` and `Savedata/save.dat`. Back up first, then compare timestamps and hashes. A missing `inputmapm.dat` alone does not establish data loss. The tested build reads the 1P and 2P files at launch and uses a built-in table for keyboard menu navigation.

The tested 1P file was 724 bytes, with a 20-byte header and 16 records of 44 bytes each. The display order differs from the record order. Never overwrite the local file with another player's 1P file. Compare executable SHA-256 values because releases may share a filename.

| Test executable | SHA-256 |
| --- | --- |
| Original | `314f64f9a24d9b20b8c5e799d5533e8982070bc225be3e42955abefda3272c39` |
| Modified | `97a27ae9b0ae8a3f3e11012a5733273a4313deae2d1728a3007d420c6947272f` |

In this case the 1P menu treated the jump binding as confirm and the Musou binding as back. Combat still used the original actions. Leaving the button list invoked the game's own binding save function. Verify behavior separately on other builds. A normal installation leaves the executable untouched.

## Verify the result

- Highlight Settings. Press A to enter, then B to go back exactly one level without reopening it. Repeat in the pause menu.
- In combat, A jumps and B performs a Musou attack. Check that X/Y, sticks, triggers and pause retain their actions.
- With permission to change bindings, record an empty slot, temporarily assign an unused button, leave the list, quit normally and check persistence after a cold start. Undo the temporary binding and retest. Without permission, inspect existing bindings only.
- The owner was satisfied with the original test. Verify each device independently, especially persistence after restarting and behavior after disconnecting and reconnecting the controller.
