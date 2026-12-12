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
- **Lightweight & Fast:** Built with zero heavy external database dependencies for smooth performance.

---

## Tech Stack

- **Language:** Python 3
- **Library:** `discord.py` (v2.0+)
- **Intents:** `Server Members Intent`

---

## Command Usage

| Command | Permission | Description | Example |
| :--- | :--- | :--- | :--- |
| `/welcome-test` | `Manage Server` | Sends a sample welcome embed card to test your setup. | `/welcome-test` |

---

## Preview

![Bot Preview](./demo.gif)

---

## Custom Bot Commissions

Looking for a custom Discord bot tailored for your server, community, or business?  
Feel free to reach out for custom development inquiries.

- **Discord:** `uras0402_95891`
- **Website:** [urasedizsevim.org](https://urasedizsevim.org)
