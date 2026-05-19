import os
from groq import Groq
from dotenv import load_dotenv
from ai.prompts import build_prompt

# Load .env safely from root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))


class GroqClient:
    def __init__(self, api_key: str = None, model: str = "llama-3.3-70b-versatile"):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")

        if not self.api_key:
            raise ValueError("Groq API key not found. Check your .env file.")

        self.client = Groq(api_key=self.api_key)
        self.model = model

    def generate_response(self, user_input: str) -> str:
        try:
            messages = build_prompt(user_input)

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.5,
                max_tokens=300
            )

            if response and response.choices:
                return response.choices[0].message.content.strip()

            return "No response received."

        except Exception as e:
            print(f"[Groq Error] {e}")
            return "Sorry, I couldn't process that."