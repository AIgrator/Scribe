# Section 13: Troubleshooting and FAQ

**Q: The program won't start or closes immediately.**
**A:** Make sure your antivirus software is not blocking Scribe. Try adding the program's folder to your antivirus exclusion list. If the error mentions `KERNEL32.dll` or `GetSystemTimePreciseAsFileTime`, your Windows version is too old — see the next question.

**Q: Does Scribe work on Windows 7?**
**A:** No. Version 1.3.0 and later require **Windows 10 (64-bit) or newer**: offline punctuation and capitalization use ONNX Runtime, which no longer supports Windows 7 or 8.1. The last release that runs on Windows 7 is [v1.2.0](https://github.com/AIgrator/Scribe/releases/tag/v1.2.0) — it works there, but it has no punctuation and capitalization. Current development targets Windows 10 and newer.

**Q: I'm speaking, but nothing is being typed.**
**A:** Check a few things:
1.  Ensure you have activated "Transcription" mode (the button should be highlighted, or you should have pressed the hotkey).
2.  Make sure your cursor is in an active text input field (e.g., a Word document, a browser search bar, or a notepad). The program types where the cursor is.
3.  Verify that the correct microphone is selected in the main window or the tray menu.
4.  Ensure the microphone is not muted and its volume is set to an adequate level in Windows settings.
5.  If the mode turns itself off immediately after you start it, Scribe could not open the microphone. Check that the device is connected and not used exclusively by another program; the exact reason is written to `app.log`. In older versions a quick stop/start could also leave the text inserter in a stopped state — update to the latest version.

**Q: The wrong language is being recognized, or it's just a nonsensical string of words.**
**A:** This means the selected model does not match the language you are speaking. Choose the correct model from the dropdown list in the main window or switch to it using a hotkey.

**Q: The hotkeys are not working.**
**A:** Hotkeys are matched by the physical key, so they keep working in any keyboard layout (English, Russian, French, ...) and after a reboot. Hotkeys saved by older versions under a Cyrillic layout, such as `Alt+ю`, still map to the same key. If a combination still does nothing:
1.  The combination may already be used by another program. Try a different one, for example `Ctrl+Alt+0`.
2.  Use `Ctrl` or `Alt` plus a key that exists in every layout (`0`–`9`, `F1`–`F12`).
3.  In rare cases, running Scribe as an administrator is required for global hotkeys to reach elevated windows.

**Q: I press the hotkey several times, but recording does not stay off.**
**A:** The mode hotkey is a toggle: the first press stops recording, the next one starts it again. If you press it ten times, the tenth press starts recording again, so the result looks like "it did not turn off". Press the combination **once** and wait a moment. Since version 1.6.2 Scribe can play a sound and show a tray notification on start and stop, so the state is obvious even when the tray icon is hidden.

**Q: Hotkeys stop working when a particular program is in focus.**
**A:** That program is probably running as administrator. Windows (UIPI) does not deliver keyboard input to a non-elevated low-level keyboard hook while an elevated window has focus, so Scribe cannot see the combination. Start that program without elevation (for example from Explorer rather than from an elevated file manager), or run Scribe as administrator as well. A common cause is a file manager set to "Run as administrator": every program it launches inherits elevation, even if the program itself has no such setting.

**Q: Where are the program settings stored?**
**A:** In `settings.json` inside the Scribe data folder:

*   installed or standalone build: `%LOCALAPPDATA%\Scribe\settings.json`;
*   portable build (empty `portable.flag` next to `Scribe.exe`): next to the executable.

The same folder holds `models/`, `records/`, `cache/` and `app.log`. At every start Scribe writes the resolved absolute path to `app.log` as `Data dir: ...`, so the log always shows exactly which folder is in use.

**Q: How do I move Scribe to another computer?**
**A:** Install Scribe on the new computer (or copy `Scribe.exe`), close it, and copy the `%LOCALAPPDATA%\Scribe` folder from the old computer to the same path on the new one. It contains `settings.json` and the downloaded models, so Scribe starts with the same language, hotkeys and models. Copying only `%LOCALAPPDATA%\Scribe\models` keeps the downloaded files, but without `settings.json` Scribe will ask for the language and model again. A portable copy is simpler: copy the whole program folder with `portable.flag` in it.

**Q: How do I make Scribe portable?**
**A:** Download `Scribe-portable.zip` from the releases page and unpack it anywhere: the archive contains `Scribe.exe` and the empty `portable.flag` file, so settings, models, records and `app.log` stay in that folder and the whole folder can be moved to another computer or a USB drive. If you already have `Scribe.exe`, create an empty file named `portable.flag` next to it. Delete the flag to go back to the shared `%LOCALAPPDATA%\Scribe` folder.

**Q: How do I reset all settings to default?**
**A:** Close the program, then delete `settings.json` from the data folder described above. The next time you launch the program, it will create a new file with default settings.

**Q: Does Scribe add punctuation and capital letters?**
**A:** Yes. The **Enable punctuation and capitalization** checkbox on the Models settings page is on by default. One offline multilingual model punctuates and capitalizes every supported language (all Vosk catalog languages except Breton). See [Section 14: Punctuation and Capitalization](./14_punctuation.md).

**Q: A short pause splits my sentence and starts a new one.**
**A:** Update to version 1.3.1 or newer. Pauses are now treated as soft boundaries: no period is added and the continuation stays lowercase. Only `?`, `!`, `...`, Enter, or a spoken sentence-ending mark end a sentence.

**Q: How do I dictate a comma, period, or question mark?**
**A:** Create rules on the Replacements tab, for example "comma" -> `[Backspace],` or "question mark" -> `[Backspace]?`. Ready-to-use examples are in [Section 14](./14_punctuation.md#dictating-punctuation-by-voice).

**Q: Does punctuation work without internet?**
**A:** Yes, once the model has been downloaded. Scribe downloads it automatically on first run into `models/punct/multi/` inside the data folder (`%LOCALAPPDATA%\Scribe`, or the program folder in portable mode). If the model is missing, basic capitalization rules still work offline.

**Q: How do I uninstall the program?**
**A:** If you used the installer, open **Settings → Apps → Installed apps**, find Scribe and choose **Uninstall**. If Scribe is still running, the uninstaller closes it automatically after you confirm the removal, so its locked files do not survive the uninstall. The uninstaller removes the program and the `%LOCALAPPDATA%\Scribe` data folder completely, including settings, records and downloaded models. After a full uninstall the next installation starts fresh, so it asks for the recognition language again. The standalone build has no uninstaller: delete `Scribe.exe`; remove the `%LOCALAPPDATA%\Scribe` folder too if you no longer need the settings and models. The portable build has no uninstaller either: just delete its folder.

**Q: How do I stop Scribe from starting automatically?**
**A:** Open **Settings → System** and clear **Start Scribe when I sign in**. The installer may have added the same startup entry, so the checkbox reads and writes the real operating-system state. No restart is needed.

**Q: I found a bug or have a suggestion.**
**A:** Great! Please report it to the developer to help make the program even better.
