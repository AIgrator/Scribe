# feedback.py
"""Audible and tray feedback for recording state changes.

The tray icon is the only other sign that recording is on, and it is easy to
miss when the taskbar is hidden or a video is playing full screen.  A short
sound and an optional tray notification make the state obvious.  Both are
independent settings and can be switched off completely.
"""
import io
import logging
import math
import os
import platform
import struct
import wave

from PyQt5.QtCore import QObject
from PyQt5.QtWidgets import QApplication, QSystemTrayIcon

logger = logging.getLogger(__name__)

_IS_WINDOWS = platform.system() == 'Windows'

# A rising tone for start and a lower one for stop: the direction itself
# tells the user what happened, even without looking at the screen.
_START_FREQUENCY = 880
_START_DURATION_MS = 90
_STOP_FREQUENCY = 440
_STOP_DURATION_MS = 120

_NOTIFICATION_TIMEOUT_MS = 3000


def _make_tone(frequency, duration_ms, sample_rate=44100, volume=0.45):
    """Builds a short mono WAV with a sine tone and soft edges.

    A plain sine wave would click at the beginning and at the end, so the
    first and last few milliseconds fade in and out.
    """
    frames = max(1, int(sample_rate * duration_ms / 1000))
    fade = max(1, int(sample_rate * 0.008))
    samples = bytearray()
    for index in range(frames):
        envelope = min(1.0, index / fade, (frames - index) / fade)
        value = int(volume * envelope * 32767
                    * math.sin(2 * math.pi * frequency * index / sample_rate))
        samples += struct.pack('<h', value)

    buffer = io.BytesIO()
    with wave.open(buffer, 'wb') as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(bytes(samples))
    return buffer.getvalue()


# Windows refuses SND_ASYNC together with SND_MEMORY ("Cannot play
# asynchronously from memory"), so the tones are written once to the data
# folder and played from there by file name.  The in-memory copies remain as a
# synchronous fallback for the unlikely case that the folder is not writable.
_START_WAV = _make_tone(_START_FREQUENCY, _START_DURATION_MS)
_STOP_WAV = _make_tone(_STOP_FREQUENCY, _STOP_DURATION_MS)

_SOUND_FILES = {
    True: ('feedback-start.wav', _START_FREQUENCY, _START_DURATION_MS),
    False: ('feedback-stop.wav', _STOP_FREQUENCY, _STOP_DURATION_MS),
}


def _sound_file_path(running):
    """Returns the cached WAV path for a start or stop tone, creating it once.

    Writing is done into a temporary file first, so two Scribe instances
    starting at the same moment cannot leave a half-written tone behind.
    """
    from scribe.utils import get_data_dir

    filename, frequency, duration = _SOUND_FILES[running]
    cache_dir = os.path.join(get_data_dir(), 'cache')
    path = os.path.join(cache_dir, filename)
    if os.path.isfile(path):
        return path

    os.makedirs(cache_dir, exist_ok=True)
    data = _make_tone(frequency, duration)
    temporary = path + '.tmp'
    with open(temporary, 'wb') as handle:
        handle.write(data)
    os.replace(temporary, path)
    return path


class Feedback(QObject):
    """Emits sounds and tray notifications when the controller changes state.

    It is a ``QObject`` so that a signal emitted from the hotkey worker thread
    is delivered on the GUI thread: ``QSystemTrayIcon.showMessage`` must not be
    called from another thread.
    """

    def __init__(self, settings_manager, tray_app=None):
        super().__init__()
        self.settings_manager = settings_manager
        self.tray_app = tray_app
        self._last_running = None
        self._last_mode = None

    def reset(self):
        """Forgets the previous state, for example after a controller reload."""
        self._last_running = None
        self._last_mode = None

    def on_state_changed(self, running, mode=None):
        """Reacts to ``VoiceTyperController.state_changed``.

        The signal is emitted for every state change and sometimes twice for
        the same transition, so only an actual change produces feedback.
        """
        running = bool(running)
        if running == self._last_running and (not running or mode == self._last_mode):
            return
        self._last_running = running
        self._last_mode = mode

        if self._is_enabled('feedback_sound', True):
            self._play_sound(running)
        if self._is_enabled('feedback_notifications', True):
            self._show_notification(running, mode)

    # --------------------------------------------------------------- helpers
    def _is_enabled(self, key, default):
        try:
            return bool(self.settings_manager.get(key, default))
        except AttributeError:
            return default

    def _play_sound(self, running):
        if not _IS_WINDOWS:
            app = QApplication.instance()
            if app is not None:
                app.beep()
            return

        import winsound

        # Play through the default audio device: unlike Beep(), this is
        # audible on laptops and desktops without a system speaker. A second
        # call interrupts the previous tone, which is what we want for a quick
        # stop/start sequence.
        try:
            winsound.PlaySound(
                _sound_file_path(running),
                winsound.SND_FILENAME | winsound.SND_ASYNC
                | winsound.SND_NODEFAULT)
            return
        except (OSError, RuntimeError):
            logger.debug("Could not play the sound file", exc_info=True)

        # The data folder may be read-only (for example a portable build on a
        # protected drive). A short synchronous tone still works there.
        wav = _START_WAV if running else _STOP_WAV
        try:
            winsound.PlaySound(
                wav, winsound.SND_MEMORY | winsound.SND_NODEFAULT)
        except RuntimeError:
            winsound.MessageBeep(winsound.MB_OK)

    def _show_notification(self, running, mode):
        tray_app = self.tray_app
        tray = getattr(tray_app, 'tray', None) if tray_app is not None else None
        if tray is None or not tray.isVisible():
            return

        texts = getattr(tray_app, 'texts', None)
        key, default = self._notification_text(running, mode)
        status = texts.get(key, default) if texts is not None else default
        title = texts.get('app_name', 'Scribe') if texts is not None else 'Scribe'
        try:
            tray.showMessage(
                title, status, QSystemTrayIcon.Information,
                _NOTIFICATION_TIMEOUT_MS)
        except Exception:  # noqa: BLE001
            logger.debug("Could not show the tray notification", exc_info=True)

    @staticmethod
    def _notification_text(running, mode):
        if mode == 'command':
            if running:
                return 'feedback_command_started', 'Command mode started'
            return 'feedback_command_stopped', 'Command mode stopped'
        if running:
            return 'feedback_transcribe_started', 'Recording started'
        return 'feedback_transcribe_stopped', 'Recording stopped'
