import datetime
import re

try:
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
    from comtypes import CLSCTX_ALL
    PYAWA_AVAILABLE = True
except Exception:
    PYAWA_AVAILABLE = False

try:
    import screen_brightness_control as sbc
    SBC_AVAILABLE = True
except Exception:
    SBC_AVAILABLE = False


class SystemController:
    def __init__(self):
        self.volume_interface = None
        if PYAWA_AVAILABLE:
            try:
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(
                    IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                self.volume_interface = interface.QueryInterface(IAudioEndpointVolume)
            except Exception:
                self.volume_interface = None

    def handle_volume(self, text: str) -> str:
        if not self.volume_interface:
            return "Volume control is not available on this system."

        # Detect percentage or keyword
        match = re.search(r'(\d+)', text)
        if match:
            level = int(match.group(1)) / 100.0
        elif "mute" in text:
            self.volume_interface.SetMute(1, None)
            return "Muted."
        elif "unmute" in text:
            self.volume_interface.SetMute(0, None)
            return "Unmuted."
        elif "up" in text or "increase" in text:
            current = self.volume_interface.GetMasterVolumeLevelScalar()
            level = min(1.0, current + 0.1)
        elif "down" in text or "decrease" in text:
            current = self.volume_interface.GetMasterVolumeLevelScalar()
            level = max(0.0, current - 0.1)
        else:
            return "Please specify volume level (e.g., volume 50%)."

        self.volume_interface.SetMasterVolumeLevelScalar(level, None)
        return f"Volume set to {int(level*100)}%."

    def handle_brightness(self, text: str) -> str:
        if not SBC_AVAILABLE:
            return "Brightness control is unavailable."

        match = re.search(r'(\d+)', text)
        if match:
            level = int(match.group(1))
            if 0 <= level <= 100:
                sbc.set_brightness(level)
                return f"Brightness set to {level}%."
            else:
                return "Brightness must be between 0 and 100."
        return "Please specify brightness level (e.g., brightness 70)."

    def handle_time_date(self, text: str) -> str:
        now = datetime.datetime.now()
        if "date" in text:
            return f"Today's date is {now.strftime('%A, %B %d, %Y')}."
        if "time" in text:
            return f"The current time is {now.strftime('%I:%M %p')}."
        return f"It is {now.strftime('%I:%M %p on %A, %B %d')}."