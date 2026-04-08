# Automated YouTube Video Engine (Open Source)

A fully automated, end-to-end YouTube video production pipeline that handles research, scripting, high-quality voiceover generation, stock footage sourcing, and video assembly.

## 🚀 Features
- **Scripting**: Powered by Qwen Plus (Alibaba Cloud / OpenRouter) or Gemini 1.5 Flash.
- **Voiceover**: 100% Free with `edge-tts` (Microsoft Edge's Neural TTS).
- **Visuals**: Automated B-roll sourcing from Pexels API.
- **Assembly**: Custom MoviePy engine for stitching, syncing, and subtitling.
- **Approval Gate**: Integrated Telegram Bot for manual approval before publishing.
- **Uploader**: Automated YouTube Data API v3 integration.

---

## 🛠️ Setup Instructions

### 1. External Account Setup (Required)
Grab your free API keys from these endpoints:
- **OpenRouter (Scripting)**: [openrouter.ai/keys](https://openrouter.ai/keys)
- **Pexels (Stock Video)**: [pexels.com/api/new/](https://www.pexels.com/api/new/)
- **Telegram Bot**: Message **[@BotFather](https://t.me/botfather)** on Telegram and create a new bot to get your `BOT_TOKEN`.
- **Google Cloud (YouTube)**: Create a project on [Google Cloud Console](https://console.cloud.google.com/), enable the **YouTube Data API v3**, and download your `client_secrets.json`.

### 2. Local Configuration
1. Clone this repository.
2. Create a `.env` file from the provided `.env.example`:
   ```bash
   cp .env.example .env
   ```
3. Fill in your API keys in the `.env` file.
4. Place your `client_secrets.json` in the root directory.

### 3. Installation & Usage
```bash
# Set up virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the engine
python3 main.py
```

## 🏗️ Project Structure
- `main.py`: The central orchestrator.
- `src/`: Core logic modules (Scripting, TTS, Assets, Assembly, Notification, Uploader).
- `temp/`: Working directory for audio/video clips.
- `requirements.txt`: Python package dependencies.

---

## 🤖 OpenClaw Integration
This project is designed to be compatible with the **OpenClaw** agent stack. To integrate:
1. Copy the `src/` directory into your agent's skills/tools folder.
2. Initialize the orchestration logic within your autonomous daily routine.
3. Configure the Telegram Bot with your OpenClaw dashboard ID for centralized notifications.
