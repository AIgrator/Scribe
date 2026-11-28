# Section 6: Settings — General and System

The settings window has two tabs for everyday options: **General** and **System**.

## General

![General settings](images/general_setting_page.png)

This tab contains mode control, auto-stop, recording feedback and colors.

*   **Mode Control Buttons:** Right from this window, you can immediately activate "Transcription" or "Commands" mode. This is useful for quickly testing the program's functionality without returning to the main window. The buttons show the current state and start or stop listening.

*   **Automatically stop listening to the microphone via:** This feature helps save resources and prevent accidental recognition by automatically turning off the microphone after a set period of silence.
    *   **How it works:** A timer starts when listening begins. Every recognized word or phrase resets the timer. If you remain silent for longer than the specified duration, listening will stop. This works for both "Transcription" and "Command" modes.
    *   **Exact interval:** Set the minutes (0–60) and seconds (0–59) in the two fields next to the label. `0 min 0 sec` means **Never**, so listening continues until you stop it yourself. For a custom value the label shows the total interval, for example `2 min 5 sec`.
    *   **Quick presets:** The **Quick** drop-down applies a ready-made interval immediately: **Never**, 10 seconds, 30 seconds, 1 minute, 5 minutes or 10 minutes. If you type a custom value, the drop-down shows **Custom** and keeps your value.

*   **Play a sound when recording starts and stops:** A short rising tone confirms that recording has started, and a lower tone confirms that it has stopped. Clear the checkbox to disable the sound completely. The sound is played in both **Transcription** and **Commands** modes.

*   **Show tray notifications when recording starts and stops:** A tray balloon repeats the same information as text and uses the **Scribe** name as its header. Clear the checkbox to disable the notifications completely. The two options are independent, so you can keep the sound and turn the notifications off, or vice versa. Both are useful when the taskbar is auto-hidden or a video is playing full screen, because the tray icon is not visible then.

*   **Transcription Button Color:** Allows you to choose the color that highlights the button in the main window and the tray icon when transcription mode is active.

*   **Command Button Color:** Similarly, allows you to set a unique color to indicate command-listening mode in the main window and tray.

*   **Tray Font Color:** Here you can select the color for the text displayed in the tray icon's tooltip. This is useful for improving readability against different desktop backgrounds.

## System

![System settings](images/system_setting_page.png)

This tab contains performance, interface language, file recording, logging and startup options. Recording feedback (sound and tray notifications) is configured on the **General** tab.

*   **CPU Load:** Sets the audio block size used for recognition. Choose **High** for the fastest response (the default, uses more CPU), **Medium** for a balance, or **Low** to reduce processor load on slower computers. Lower load may slightly increase recognition latency.

*   **Interface language:** Here you can change the application's interface language. The new language is applied when you click **OK**.

*   **Save to File:** Tick **Save transcription to file** to save the final transcription results to a text file in the records folder. Use **Open Records Folder** to find them in Explorer.

*   **Logging:** Tick **Log program activity to file** to write a technical log that helps diagnose issues. **Log Level** controls how much detail is written, from **Debug** (maximum detail) to **Critical** (errors only). Changes to logging take effect after restarting Scribe.

*   **Start Scribe when I sign in:** Adds or removes Scribe from the current user's startup list. The checkbox reads the real state of the operating system, so it also reflects an entry created by the installer. The change is applied immediately, without pressing **OK**. It works for both the installed and the portable build. The **Startup** group is hidden on platforms where autostart is not supported.

Click **OK** to save the remaining changes. **Cancel** closes the window without saving them, but it does not undo the startup checkbox, which is applied immediately.
