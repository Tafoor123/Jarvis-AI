from faster_whisper import WhisperModel


class WhisperTranscriber:
    def __init__(self, model_size="base"):
        print("[Whisper] Loading model... (first time may take a while)")

        self.model = WhisperModel(
            model_size,
            device="cpu",
            compute_type="int8"
        )

        print("[Whisper] Model loaded.")

    def transcribe(self, audio_path: str) -> str:
        try:
            segments, _ = self.model.transcribe(audio_path)

            text = " ".join([segment.text for segment in segments])
            return text.strip()

        except Exception as e:
            print(f"[Transcriber Error] {e}")
            return ""