import re


class IntentClassifier:
    def __init__(self):
        # Fast keyword-based intent detection
        self.command_patterns = [
            r"\bopen\b",
            r"\bplay\b",
            r"\bsearch\b",
            r"\blaunch\b",
            r"\bstart\b",
            r"\bclose\b",
            r"\bvolume\b",
            r"\bbrightness\b",
            r"\btime\b",
            r"\byoutube\b",
            r"\bchrome\b",
            r"\bgoogle\b",
            r"\bpresentation\b",
            r"\bppt\b",
            r"\bslides\b",
            r"\bpowerpoint\b",
            r"\bdate\b",
            r"\bmute\b",
            r"\bunmute\b",
        ]

    def is_command(self, text: str) -> bool:
        """Return True if input looks like a system command."""
        text = text.lower()
        for pattern in self.command_patterns:
            if re.search(pattern, text):
                return True
        return False