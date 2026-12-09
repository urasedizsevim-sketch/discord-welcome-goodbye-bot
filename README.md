# Automated Discord Welcome & Greeting Bot

A reliable and lightweight Discord bot built in Python to automatically welcome new members to your server. Designed with modern Slash Commands, customizable greeting messages, and a clean Embed UI output.

![Python](https://img.shields.io/badge/python-v3.10%2B-blue?style=flat-square&logo=python)
![discord.py](https://img.shields.io/badge/discord.py-v2.0%2B-blue?style=flat-square&logo=discord)
![License](https://img.shields.io/badge/license-MIT-orange?style=flat-square)

---

## Features

- **Instant Member Detection:** Automatically triggers via Discord's `on_member_join` gateway event the moment a user joins the server.
- **Structured Embed UI:** Sends a clean, customizable welcome card featuring the new member's avatar, username, and live server member count.
- **Modern Slash Commands:** Includes admin configuration and testing commands built with Discord's Application Commands API (`/setup`, `/test_welcome`).
- **Auto-Role Assignment:** Optional automatic default role assignment upon joining (configurable).
- **Lightweight & Fast:** Zero heavy external databases required; runs smoothly with minimal resource usage.

---

## Tech Stack

- **Language:** Python 3
- **Library:** `discord.py` (v2.0+)
- **Intents:** `Members` & `Message Content` Gateway Intents

---

## Command Usage

| Command | Arguments | Description | Example |
| :--- | :--- | :--- | :--- |
| `/setwelcome` | `channel` | Sets the target text channel for automated welcome messages. | `/setwelcome channel:#welcome` |
| `/testwelcome` | `None` | Simulates a member join event to preview the welcome embed card. | `/testwelcome` |

---

## Preview

![Bot Preview](./demo.jpg)

---

## Custom Bot Commissions

Looking for a custom Discord bot tailored for your server, community, or business?  
Feel free to reach out for custom development inquiries.

- **Discord:** `your_discord_username`
