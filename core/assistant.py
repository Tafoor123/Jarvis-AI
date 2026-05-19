from core.intent_classifier import IntentClassifier
from core.memory import Memory
from ai.groq_client import GroqClient
from executor.command_router import CommandRouter


class Assistant:
    def __init__(self, tts=None):
        self.classifier = IntentClassifier()
        self.memory = Memory()
        self.llm = GroqClient()
        self.executor = CommandRouter(llm=self.llm)
        self.tts = tts

    def process(self, user_input: str) -> dict:
        if not user_input or not user_input.strip():
            return {"type": "error", "response": "Empty input"}

        user_input = user_input.strip()
        self.memory.add("user", user_input)

        if self.classifier.is_command(user_input):
            return self._handle_command(user_input)
        else:
            return self._handle_ai(user_input)

    def _handle_ai(self, user_input: str) -> dict:
        """
        Handles AI queries using Groq (with custom overrides).
        """
        lower_input = user_input.lower().strip()

    # 🧑‍💻 Custom override: who created Jarvis?
        if any(phrase in lower_input for phrase in [
            "who created you",
            "who made you",
            "who built you",
            "who is your creator",
            "who's your creator",
            "who programmed you",
            "who developed you",
        ]):
            response = "Master Taifoor created me. I am his humble creation, designed to assist and serve."
        else:
            response = self.llm.generate_response(user_input)

        self.memory.add("assistant", response)
        self._speak(response)
        return {"type": "ai", "response": response}

    def _handle_command(self, user_input: str) -> dict:
        try:
            response = self.executor.execute(user_input)
        except Exception as e:
            response = f"Error executing command: {e}"
        self.memory.add("assistant", response)
        self._speak(response)
        return {"type": "command", "response": response}

    def _speak(self, text):
        if self.tts:
            try:
                self.tts.speak(text)
            except Exception:
                pass