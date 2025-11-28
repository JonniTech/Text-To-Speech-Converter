<!-- Header / Animated typing -->

![Typing animation](assets/typing.svg)

# 🎤 Text to Speech

![PyPI - Python Version](https://img.shields.io/badge/python-%3E%3D3.8-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Build](https://img.shields.io/badge/build-passing-brightgreen)

A tiny, friendly Text-to-Speech utility to convert text into natural-sounding audio. Use it for quick demos, accessibility helpers, presentations, or local automation workflows.

---

## ✨ Features

- 🎧 Natural-sounding audio output
- ⚡ Fast startup and easy scripting
- 🔌 Minimal dependencies — works cross-platform
- 🛠️ Simple example script included (`main.py`)

## 🔍 Demo

The header above is an animated typing SVG used to give the README some personality. It is a native SVG with a typing reveal and a blinking cursor — works directly on GitHub and most markdown renderers.

## 🚀 Quick Start

1. Clone the repo

```bash
git clone https://github.com/yourname/your-repo-name.git
cd "Text to speech"
```

2. (Optional) create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
# Recommended: use `uv` to install and sync deps (see below)
# Or install dependencies with pip if you manage them via a requirements file
# (pip install -r requirements.txt)
```

3. Run the example

```bash
python main.py
```

> Tip: `main.py` is a compact example — edit it to use your favorite voice or backend.

## 🧭 Usage (example)

Include a short example showing how to feed text and receive audio — e.g.:

```py
from main import speak

speak("Hello — this is a quick text-to-speech demo!")
```

## 🧩 Using edge-tts with uv (recommended)

This project uses edge-tts (Microsoft Neural voices) — you can run the example using the fast `uv` package manager. `uv` will create and manage virtual environments, install your `pyproject.toml` dependencies, and run scripts smoothly.

### Install uv (one of the options)

```bash
# macOS / Linux - quick installer
curl -LsSf https://astral.sh/uv/install.sh | sh

# or with pipx
pipx install uv

# or via pip
pip install uv
```

### Option A — project environment (recommended)

```bash
# create a local .venv for the project
uv venv

# activate (shell)
source .venv/bin/activate

# install dependencies from pyproject.toml
uv sync

# run the example
python main.py
```

### Option B — run the script directly (ephemeral environment)

```bash
# uv will create a short-lived environment with the declared deps and run your script
uv run main.py
```

### Quick note — what `main.py` does

`main.py` uses `edge-tts` and asyncio to generate an MP3 using a neural voice — for example:

```py
import asyncio
import edge_tts

async def main():
	text = "Hello from edge-tts!"
	voice = "en-US-KaiNeural"
	await edge_tts.Communicate(text, voice).save("output.mp3")

asyncio.run(main())
```

`main.py` already provides a convenient `speak(text, voice, output, rate, play)` helper you can import and use directly from other modules (see the usage snippet above).

## 🤝 Contributing

Contributions and suggestions are welcome. Please open issues or PRs and follow the repo's code style and tests.

## 📄 License

MIT — see the `LICENSE` file for full terms.
