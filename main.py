import logging
import os

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
log = logging.getLogger("welcome-bot")

TOKEN = os.getenv("DISCORD_TOKEN", "").strip()
WELCOME_CHANNEL_ID = os.getenv("WELCOME_CHANNEL_ID", "").strip()
GOODBYE_CHANNEL_ID = os.getenv("GOODBYE_CHANNEL_ID", "").strip()
GUILD_ID = os.getenv("GUILD_ID", "").strip()
WELCOME_MESSAGE = os.getenv(
    "WELCOME_MESSAGE",
    "Welcome {mention}! We are now {count} members strong.",
)
GOODBYE_MESSAGE = os.getenv(
    "GOODBYE_MESSAGE",
    "{name} has left the server. See you later!",
)
WELCOME_COLOR = os.getenv("WELCOME_COLOR", "5865F2").strip()
GOODBYE_COLOR = os.getenv("GOODBYE_COLOR", "ED4245").strip()

WELCOME_FALLBACK_NAMES = ("welcome", "general", "greetings", "main")


def parse_color(value: str, default: int) -> int:
    try:
        return int(value.replace("#", "").replace("0x", ""), 16)
    except ValueError:
        return default


def parse_id(value: str):
    if not value.isdigit():
        return None
    return int(value)


WELCOME_CHANNEL = parse_id(WELCOME_CHANNEL_ID)
GOODBYE_CHANNEL = parse_id(GOODBYE_CHANNEL_ID)
GUILD = parse_id(GUILD_ID)
WELCOME_EMBED_COLOR = parse_color(WELCOME_COLOR, 0x5865F2)
GOODBYE_EMBED_COLOR = parse_color(GOODBYE_COLOR, 0xED4245)


def render(template: str, **values: str) -> str:
    text = template
    for key, value in values.items():
        text = text.replace("{" + key + "}", value)
    return text


def find_welcome_channel(guild: discord.Guild):
    if WELCOME_CHANNEL:
        channel = guild.get_channel(WELCOME_CHANNEL)
        if isinstance(channel, discord.TextChannel):
            return channel

    for name in WELCOME_FALLBACK_NAMES:
        channel = discord.utils.get(guild.text_channels, name=name)
        if channel is not None:
            return channel

    return guild.system_channel


def find_goodbye_channel(guild: discord.Guild):
    if GOODBYE_CHANNEL:
        channel = guild.get_channel(GOODBYE_CHANNEL)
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
        color=WELCOME_EMBED_COLOR,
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
    embed = discord.Embed(description=text, color=GOODBYE_EMBED_COLOR)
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
        if GUILD:
            guild = discord.Object(id=GUILD)
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
            log.info("Slash commands synced to guild %s.", GUILD)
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
            "Welcome channel not found. Check WELCOME_CHANNEL_ID in your .env file.",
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
    if not TOKEN:
        raise SystemExit(
            "DISCORD_TOKEN is not set. Copy .env.example to .env and add your token."
        )

    bot.run(TOKEN, log_handler=None)


if __name__ == "__main__":
    main()
