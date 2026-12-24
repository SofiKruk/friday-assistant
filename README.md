<p align="center"><img src="docs/banner.svg" alt="F.R.I.D.A.Y." width="100%"></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Swift-5-F05138?logo=swift&logoColor=white" alt="Swift">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
</p>

A small voice assistant that listens, answers out loud and remembers what you tell it. Speech recognition is done with Apple's Speech framework (Swift), the logic is written in Python.

## Features

- Hands-free voice input with automatic end-of-phrase detection
- Spoken replies using the built-in macOS `say` command
- Remembers your name and favorite things between sessions
- Keeps a conversation history
- No third-party Python packages

## How it works

```mermaid
flowchart LR
    Mic([Microphone]) --> L[listener.swift]
    L -- phrase --> M[main.py]
    M --> H[command_handler.py]
    H <--> Mem[(memory.json)]
    M --> S[speech.py]
    S --> Speaker([Speaker])
    M -- resume --> L
```

The listener pauses while FRIDAY is talking, so it never hears itself.

## Getting started

Requirements: macOS, Python 3.9+, Xcode Command Line Tools (`xcode-select --install`).

```bash
git clone https://github.com/SofiKruk/friday-assistant.git
cd friday-assistant
python3 main.py
```

On the first run, allow access to the microphone and speech recognition.

## Voice commands

| Say | FRIDAY will |
| --- | --- |
| "Hello" / "How are you" | answer you |
| "What is your name" | introduce itself |
| "My name is Alex" | remember your name |
| "What is my name" | tell you your name |
| "My favorite color is blue" | save a preference |
| "What is my favorite color" | recall it |
| "Delete my favorite color" | forget it |
| "Show preferences" | list everything saved |
| "Show history" | show the last 5 exchanges |
| "Help" | list basic commands |
| "Exit" | shut down |

## Project structure

```
friday-assistant/
├── main.py                  # entry point
├── brain/command_handler.py # command routing
├── memory/memory_manager.py # persistent memory
├── voice/
│   ├── speech.py            # text-to-speech
│   └── swift/listener.swift # speech recognition
└── tests/                   # unit tests
```

## Tests

```bash
python3 -m unittest discover -v
```

## Privacy

Your data is stored locally in `memory.json`, which is excluded from Git. Speech recognition is handled by Apple and may send audio to Apple's servers.

## Roadmap

- [ ] More natural command matching
- [ ] Russian language support
- [ ] AI-powered answers
