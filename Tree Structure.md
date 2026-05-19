Jarvis-AI/
│
├── main.py                     # Entry point (runs the app)
├── config.py                   # API keys, settings
├── requirements.txt            # All dependencies                     ✅
│
├── gui/                        # 🎨 GUI (PyQt)                        ✅
│   ├── main_window.py          # Main interface                        ✅
│   ├── components.py           # Buttons, input box, animations        ✅
│   └── styles.qss              # Futuristic styling (dark theme)       ✅
│
├── core/                       # 🧠 Brain (logic layer)                ✅
│   ├── assistant.py            # Main orchestrator                     ✅
│   ├── intent_classifier.py    # Decide: command vs AI question         ✅
│   └── memory.py               # (optional future context memory)       ✅
│
├── audio/                      # 🎤 Voice system                      ✅
│   ├── listener.py             # Mic handling (trigger-based)          ✅
│   ├── transcriber.py          # Whisper (faster-whisper)              ✅
│   └── tts.py                  # Text-to-speech (pyttsx3)              ✅
│
├── ai/                         # 🤖 LLM (Groq)                         ✅
│   ├── groq_client.py          # API connection                         ✅
│   └── prompts.py              # Prompt templates                       ✅
│
├── executor/                   # ⚙️ Task execution
│   ├── command_router.py       # Routes commands to modules
│   ├── system_control.py       # Volume, brightness, time
│   ├── browser.py              # Open sites, YouTube, search
│   └── ppt_generator.py        # PowerPoint creation
│
├── utils/                      # 🧩 Helpers
│   ├── logger.py               # Logging system
│   ├── helpers.py              # Common functions
│   └── constants.py            # Fixed values
│
├── assets/                     # 🎨 UI assets
│   ├── icons/                  # Mic icons, buttons
│   └── sounds/                 # UI sounds (optional)
│
└── data/                       # 📂 Runtime data
    ├── temp_audio/             # Recorded audio files
    └── generated/              # PPTs, outputs