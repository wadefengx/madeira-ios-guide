# 05 · Add your games

[Home](../../README.en.md) · [Upstream library guide](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/LIBRARY.md)

1. Start with a complete Windows game folder you have the right to use. Keep its subfolders, language packs and assets. If you only have an installer, follow the publisher's instructions first and check whether the installation can be moved. Adding a game doesn't require re-signing Madeira.
2. Open Madeira once to initialize it. Transfer the game using Finder File Sharing, Apple Devices file sharing on Windows or the Files app. If the computer can't see Madeira, use your own external drive and copy the folder in Files. Open **On My iPhone** or **On My iPad**, then go to **Madeira → wine → drive_c → Games → your game folder**. Create `Games` if needed. Avoid overwriting a folder with the same name.
3. Wait for the copy to finish. Check the folder size and main executable. Tap **+** in the library and select the game's actual `.exe`. Avoid uninstallers, drivers and setup scripts. In versions with Steam support, you can also sign in to your own account under **Store** and install games you own. If cloud saves conflict, keep both copies first.
4. [Enable JIT](04-jit-and-vpn.md) and try the default settings until you reach the title screen. Check graphics, sound and [controls](06-controllers.md). Save in a new slot, exit normally, then reopen the game and load the save. Try again with the computer disconnected. Some launchers, system drivers and online checks may be incompatible.

## Change the language of a Steam game

**Game details → Steam → Game language** saves your preference. You still need to download the language pack.

1. Choose the language, then look under **Installed language** and select **`Download in <language>`**.
2. Wait for verification and the download to finish. If **Installed language** still shows the old language, the pack isn't installed yet.
3. Once **Installed language** shows your choice, launch the game.

Support for Simplified and Traditional Chinese varies by game. *NARUTO SHIPPUDEN: Ultimate Ninja STORM 4* (Steam app ID `349040`) offers Traditional Chinese only among the Chinese language options. A global preference for Simplified Chinese falls back to English. Under **Game details → Steam**, choose **繁體中文** (Traditional Chinese) for this game and tap **`Download in 繁體中文`**. The per-game choice overrides your global preference, so you can leave other games unchanged.

**Game details → Compatibility → Windows language** sets Wine's code page and fonts. It doesn't download or switch Steam content. If the game still uses the old language, see [troubleshooting](08-troubleshooting.md).
