from executor.system_control import SystemController
from executor.browser import BrowserController
from executor.ppt_generator import PPTGenerator

class CommandRouter:
    def __init__(self, llm=None):          # <-- llm is now a parameter
        self.system = SystemController()
        self.browser = BrowserController()
        self.ppt = PPTGenerator(groq_client=llm)   # now it's defined

    def execute(self, user_input: str) -> str:
        """Parse the input and dispatch to the correct handler."""
        inp = user_input.lower().strip()

        # Volume control
        if any(word in inp for word in ["volume", "unmute", "mute"]):
            return self.system.handle_volume(inp)

        # Brightness
        if "brightness" in inp:
            return self.system.handle_brightness(inp)

        # System commands like time, date
        if any(word in inp for word in ["time", "date"]):
            return self.system.handle_time_date(inp)

        # Browser / web commands
        if any(word in inp for word in ["open", "search", "youtube", "google", "chrome", "browser", "play"]):
            return self.browser.handle(inp)

        # PowerPoint generation
        if "presentation" in inp or "ppt" in inp or "slides" in inp:
            return self.ppt.handle(inp)

        # Fallback
        return f"Command not recognized: {user_input}"

    def handle_unknown(self, original: str) -> str:
        return f"Sorry, I don't know how to '{original}' yet."