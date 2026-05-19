import webbrowser
import re

try:
    import pywhatkit as kit
    PYWHA_AVAILABLE = True
except ImportError:
    PYWHA_AVAILABLE = False


class BrowserController:
    def handle(self, text: str) -> str:
        inp = text.lower()

        # YouTube search / play
        if "youtube" in inp:
            query = self._extract_query(text, ["youtube", "play", "search", "video"])
            if query:
                webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
                return f"Searching YouTube for '{query}'."
            else:
                webbrowser.open("https://www.youtube.com")
                return "Opening YouTube."

        # Google search
        if "google" in inp or "search" in inp:
            query = self._extract_query(text, ["google", "search", "for"])
            if query:
                webbrowser.open(f"https://www.google.com/search?q={query}")
                return f"Searching Google for '{query}'."
            return "What should I search for?"

        # Play a song (pywhatkit if available)
        if "play" in inp:
            song = self._extract_query(text, ["play"])
            if song and PYWHA_AVAILABLE:
                try:
                    kit.playonyt(song)
                    return f"Playing '{song}' on YouTube."
                except Exception as e:
                    return f"Could not play song: {e}"
            elif song:
                webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
                return f"Searching for '{song}' on YouTube."
            else:
                return "What should I play?"

        # Open a website (e.g., "open github.com")
        if "open" in inp:
            # Try to extract URL or site name
            parts = text.split()
            for part in parts:
                if "." in part:  # likely a domain
                    url = part if part.startswith("http") else f"https://{part}"
                    webbrowser.open(url)
                    return f"Opening {url}"
            # If no domain, treat whole phrase as site
            site = text.replace("open", "").strip()
            if site:
                webbrowser.open(f"https://{site}.com")
                return f"Opening {site}.com"
            return "Which website should I open?"

        return "Browser command not understood."

    def _extract_query(self, text: str, trigger_words: list) -> str:
        """Remove trigger words and return remaining text as query."""
        pattern = r'\b(?:' + '|'.join(re.escape(w) for w in trigger_words) + r')\b'
        return re.sub(pattern, '', text, flags=re.IGNORECASE).strip()