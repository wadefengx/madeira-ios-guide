# 11 · Start with a light workload on older devices

[Compatibility check](00-compatibility.md) · [Troubleshooting](08-troubleshooting.md)

1. Confirm that JIT is on. Record the **Memory+** status. It depends on signing entitlements, so changing graphics settings won't enable it. See the [upstream Memory+ guide](https://github.com/willfaust/Madeira/blob/v0.3.30/docs/guides/17-memory-plus.md). This guide doesn't require giving a third-party account service any extra permissions.
2. Use a small 2D game or another lightweight title you own as a baseline. Start with default settings and reach a playable scene. Note loading time, graphics, audio and input. Save in a new slot first.
3. If the only issue is low frame rate, try 1280×720 or lower and a 30 FPS cap where the game offers those options. Then lower shadows, anti-aliasing and textures in that order. Change one setting at a time and retest the same scene. These values are starting points. Actual performance varies.
4. If the game goes black or quits, check whether JIT is still active, whether other games work and whether the logs show a graphics component load failure or a memory warning. Lowering resolution may have no effect if an OS graphics feature is missing. Leave the minimum OS fields unchanged. Stop if the device gets noticeably hot or the app keeps quitting.
5. Restore the original settings and reproduce the result before drawing conclusions. Exit normally, relaunch and load the save. Try again after disconnecting the computer. Preserve the original controller configuration and saves.

Only compare results for the same device, game version and scene. Results on a recent iPad mini don't predict performance on an A10 or A12.
