import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import os
import time


class AudioListener:
    def __init__(self, sample_rate=16000, channels=1, duration=3):
        self.sample_rate = sample_rate
        self.channels = channels
        self.duration = duration
        self.output_dir = "data/temp_audio"
        os.makedirs(self.output_dir, exist_ok=True)

    def record(self, filename: str = None) -> str:
        if filename is None:
            filename = f"recording_{int(time.time())}.wav"

        filepath = os.path.join(self.output_dir, filename)

        try:
            print("[Listener] Recording...")

            recording = sd.rec(
                int(self.duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=self.channels,
                dtype="int16",
                blocking=True   # ✅ safer than sd.wait()
            )

            wav.write(filepath, self.sample_rate, recording)

            print("[Listener] Done.")
            return filepath

        except Exception as e:
            print(f"[Listener Error] {e}")
            return None