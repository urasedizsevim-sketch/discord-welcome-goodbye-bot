# Automated Discord Welcome & Goodbye Bot

A reliable and lightweight Discord bot built in Python to automatically welcome new members and send goodbye messages when users leave. Designed with modern Slash Commands, customizable message templates, smart channel fallback, and clean Embed UI output.

![Python](https://img.shields.io/badge/python-v3.10%2B-blue?style=flat-square&logo=python)
![discord.py](https://img.shields.io/badge/discord.py-v2.0%2B-blue?style=flat-square&logo=discord)
![License](https://img.shields.io/badge/license-MIT-orange?style=flat-square)

---

## Features

- **Automated Welcome & Goodbye Events:** Detects member joins and leaves in real-time using Discord's Gateway Intents.
- **Customizable Templates & Placeholders:** Supports dynamic variables (`{mention}`, `{name}`, `{server}`, `{count}`) for personalized greeting and farewell messages.
- **Smart Channel Detection:** Automatically locates channels named `welcome`, `general`, `greetings`, or `main` (or falls back to the system channel) if no specific Channel ID is provided.
- **Modern Slash Commands:** Includes `/welcome-test` (restricted to `Manage Server` permissions) to preview the embed card instantly.
- **Easy Environment Setup:** Fully configurable via a simple `.env` file with zero external database dependencies.

---

## Tech Stack

- **Language:** Python 3
- **Library:** `discord.py` (v2.0+)
- **Configuration:** `python-dotenv` (`.env`)
- **Intents:** `Server Members Intent`

---

## Setup & Installation

1. **Create Bot Application:** Go to the [Discord Developer Portal](https://discord.com/developers/applications), create a new application, and copy the token from the **Bot** tab.
2. **Enable Gateway Intents:** Under **Bot > Privileged Gateway Intents**, enable **SERVER MEMBERS INTENT** *(Required)*.
3. **Invite the Bot:** Use **OAuth2 > URL Generator** with `bot` and `applications.commands` scopes. Required permissions:
   - `View Channels`
   - `Send Messages`
   - `Embed Links`
4. **Configure Environment:** Copy `.env.example` to `.env` in the root folder and fill in your credentials.
5. **Install & Run:**
   ```bat
   py -m pip install -r requirements.txt
   start.bat
