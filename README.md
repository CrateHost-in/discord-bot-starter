# Discord bot starter

A single-server Discord bot with two private slash command replies. `/ping` checks interaction delivery. `/status` shows process uptime and Discord gateway heartbeat latency. No message content access or database is required.

## Create a dedicated test bot

1. Create an application in the [Discord Developer Portal](https://discord.com/developers/applications). Generate a bot token and store it in your host's secret manager.
2. Install it in a test server with the bot and applications.commands scopes. Leave Administrator and privileged intents disabled. Use the default Gateway delivery mode.
3. Enable Developer Mode in Discord and copy the server ID. Set GUILD_ID to that number and DISCORD_TOKEN to the token.
4. Set SYNC_COMMANDS=1 for the first launch. **Sync replaces the application's guild command set for that server.** Use a fresh application. Remove this flag after registration and enable it again when command definitions change.

## Run on Linux

Use Python 3.12. The following assumes your host has injected the environment variables above.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python bot.py
```

For [CrateHost bot hosting](https://cratehost.in/bot-hosting), select a Python runtime, install requirements.txt and use `python bot.py` as the start command. No public HTTP port is needed.

## Docker

```sh
docker build -t guild-bot .
docker run --rm -e DISCORD_TOKEN -e GUILD_ID -e SYNC_COMMANDS guild-bot
```

Run one replica. Look for the sync and connection messages, then invoke both commands in the selected server. Gateway heartbeat measures the Discord connection. Measure handler runtime separately if a command feels slow.

Tests exercise the command tree and mocked interactions offline. See the [discord.py interaction reference](https://discordpy.readthedocs.io/en/stable/interactions/api.html) for adding commands.

## Tests

Run `python -m unittest -v` from the repository root.
