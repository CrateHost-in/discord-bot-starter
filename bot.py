"""Small Discord gateway bot for a dedicated Discord application."""

import math
import os
import time

import discord
from discord import app_commands


class Bot(discord.Client):
    def __init__(self, guild_id):
        super().__init__(
            intents=discord.Intents.none(),
            allowed_mentions=discord.AllowedMentions.none(),
        )
        self.guild = discord.Object(id=guild_id)
        self.tree = app_commands.CommandTree(self)
        self.started = time.monotonic()
        self.tree.add_command(status, guild=self.guild)
        self.tree.add_command(ping, guild=self.guild)

    async def setup_hook(self):
        if os.getenv("SYNC_COMMANDS") == "1":
            await self.tree.sync(guild=self.guild)
            print("Synced guild commands", flush=True)

    async def on_ready(self):
        print(f"Connected as {self.user}", flush=True)


def format_status(seconds, latency):
    hours, rem = divmod(int(seconds), 3600)
    value = f"{latency * 1000:.0f} ms" if math.isfinite(latency) else "pending"
    return f"Uptime {hours}h {rem // 60}m | Gateway heartbeat {value}"


@app_commands.command(description="Check the Discord interaction connection")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong", ephemeral=True)


@app_commands.command(description="Show process uptime and Discord gateway latency")
async def status(interaction: discord.Interaction):
    client = interaction.client
    await interaction.response.send_message(
        format_status(time.monotonic() - client.started, client.latency), ephemeral=True
    )


if __name__ == "__main__":
    token = os.getenv("DISCORD_TOKEN", "").strip()
    guild = os.getenv("GUILD_ID", "")
    if not token or not guild.isdecimal() or int(guild) <= 0:
        raise SystemExit("Provide DISCORD_TOKEN and a positive numeric GUILD_ID")
    Bot(int(guild)).run(token)
