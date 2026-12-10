import logging
from pathlib import Path

import discord
from discord import app_commands
from discord.ext import commands

# =====================================================================
#  SETUP - EDIT ONLY THE VALUES BELOW
#  1. Paste your bot token into DISCORD_TOKEN
#  2. Paste your Discord server (guild) ID into GUILD_ID
#  Then run:  py bot.py
# =====================================================================
DISCORD_TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"
GUILD_ID = 0  # Your server ID. Use 0 to sync slash commands globally.

WELCOME_CHANNEL_ID = 0  # Channel for welcome messages. 0 = auto-detect.
GOODBYE_CHANNEL_ID = 0  # Channel for goodbye messages. 0 = disabled.

WELCOME_MESSAGE = "Welcome {mention}! We are now {count} members strong."
GOODBYE_MESSAGE = "{name} has left the server. See you later!"

WELCOME_COLOR = 0x5865F2
GOODBYE_COLOR = 0xED4245
# =====================================================================


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
log = logging.getLogger("welcome-bot")

WELCOME_FALLBACK_NAMES = ("welcome", "general", "greetings", "main")


def render(template: str, **values: str) -> str:
    text = template
    for key, value in values.items():
        text = text.replace("{" + key + "}", value)
    return text


def find_welcome_channel(guild: discord.Guild):
    if WELCOME_CHANNEL_ID:
        channel = guild.get_channel(WELCOME_CHANNEL_ID)
        if isinstance(channel, discord.TextChannel):
            return channel

    for name in WELCOME_FALLBACK_NAMES:
        channel = discord.utils.get(guild.text_channels, name=name)
        if channel is not None:
            return channel

    return guild.system_channel


def find_goodbye_channel(guild: discord.Guild):
    if GOODBYE_CHANNEL_ID:
        channel = guild.get_channel(GOODBYE_CHANNEL_ID)
        if isinstance(channel, discord.TextChannel):
            return channel
    return None


def build_welcome_embed(member: discord.Member) -> discord.Embed:
    guild = member.guild
    text = render(
        WELCOME_MESSAGE,
        mention=member.mention,
        name=member.display_name,
        server=guild.name,
        count=str(guild.member_count),
    )
    embed = discord.Embed(
        title=f"Welcome to {guild.name}!",
        description=text,
        color=WELCOME_COLOR,
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="Member", value=member.display_name, inline=True)
    embed.add_field(name="Member Count", value=str(guild.member_count), inline=True)
    embed.add_field(name="Account Created", value=discord.utils.format_dt(member.created_at, "R"), inline=True)
    embed.set_footer(text=f"ID: {member.id}")
    embed.timestamp = discord.utils.utcnow()
    return embed


def build_goodbye_embed(member: discord.Member) -> discord.Embed:
    guild = member.guild
    text = render(
        GOODBYE_MESSAGE,
        mention=member.mention,
        name=member.display_name,
        server=guild.name,
        count=str(guild.member_count),
    )
    embed = discord.Embed(description=text, color=GOODBYE_COLOR)
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_footer(text=f"ID: {member.id}")
    embed.timestamp = discord.utils.utcnow()
    return embed


class WelcomeBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.members = True
        intents.guilds = True
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        if GUILD_ID:
            guild = discord.Object(id=GUILD_ID)
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
            log.info("Slash commands synced to guild %s.", GUILD_ID)
        else:
            await self.tree.sync()
            log.info("Slash commands synced globally.")

    async def on_ready(self):
        log.info("Logged in as %s (%s).", self.user, self.user.id)
        log.info("Active in %s guild(s).", len(self.guilds))

    async def on_member_join(self, member: discord.Member):
        channel = find_welcome_channel(member.guild)
        if channel is None:
            log.warning("No welcome channel found for %s.", member.guild.name)
            return

        try:
            await channel.send(content=member.mention, embed=build_welcome_embed(member))
        except discord.Forbidden:
            log.warning("Missing permission to send messages in #%s.", channel.name)
        except discord.HTTPException as exc:
            log.error("Failed to send welcome message: %s", exc)

    async def on_member_remove(self, member: discord.Member):
        channel = find_goodbye_channel(member.guild)
        if channel is None:
            return

        try:
            await channel.send(embed=build_goodbye_embed(member))
        except discord.Forbidden:
            log.warning("Missing permission to send messages in #%s.", channel.name)
        except discord.HTTPException as exc:
            log.error("Failed to send goodbye message: %s", exc)


bot = WelcomeBot()


@bot.tree.command(name="welcome-test", description="Sends a sample welcome message for testing.")
@app_commands.default_permissions(manage_guild=True)
async def welcome_test(interaction: discord.Interaction):
    if interaction.guild is None:
        await interaction.response.send_message("This command can only be used in servers.", ephemeral=True)
        return

    channel = find_welcome_channel(interaction.guild)
    if channel is None:
        await interaction.response.send_message(
            "Welcome channel not found. Set WELCOME_CHANNEL_ID at the top of bot.py.",
            ephemeral=True,
        )
        return

    try:
        await channel.send(content=interaction.user.mention, embed=build_welcome_embed(interaction.user))
    except discord.Forbidden:
        await interaction.response.send_message(
            f"I don't have permission to send messages in {channel.mention}.",
            ephemeral=True,
        )
        return

    await interaction.response.send_message(
        f"Test message sent to {channel.mention}.",
        ephemeral=True,
    )


def main():
    token = DISCORD_TOKEN.strip()
    if not token or token.count(".") != 2 or len(token) < 50:
        raise SystemExit(
            "No valid bot token is set in this file:\n"
            f"  {Path(__file__).resolve()}\n"
            "Open that exact file and put your bot token in DISCORD_TOKEN at the top."
        )

    try:
        bot.run(token, log_handler=None)
    except discord.PrivilegedIntentsRequired:
        raise SystemExit(
            "SERVER MEMBERS INTENT is not enabled for this bot.\n"
            "Fix it here:\n"
            "  https://discord.com/developers/applications -> your app -> Bot\n"
            "  -> Privileged Gateway Intents -> turn ON 'SERVER MEMBERS INTENT' -> Save\n"
            "Then run: py bot.py"
        )


if __name__ == "__main__":
    main()
