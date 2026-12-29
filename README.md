# Discord bot starter

A Python bot for one Discord server. It uses Discord's Gateway and needs no public HTTP port, database or message content access.

| Command | Private reply |
| --- | --- |
| `/ping` | Returns **Pong** to confirm that the bot received the interaction. |
| `/status` | Shows process uptime and the latest Gateway heartbeat latency. |

## Register a test application

1. Create a dedicated application in the [Discord Developer Portal](https://discord.com/developers/applications). Keep the default Gateway delivery mode.
2. Install it on a test server with the `bot` and `applications.commands` scopes. Leave Administrator and privileged intents disabled.
3. Enable Developer Mode in Discord and copy the server ID. Configure the following variables in your shell or hosting panel.

| Variable | Value |
| --- | --- |
| `DISCORD_TOKEN` | Bot token from the developer portal. Store it as a runtime secret. |
| `GUILD_ID` | Numeric ID of the server that should receive the commands. |
| `SYNC_COMMANDS` | Set to `1` on first launch and when command definitions change. Otherwise leave unset. |

**Sync replaces this application's guild commands on the selected server.** Use a separate application if another bot already manages commands there.

## Run with Python 3.12

From a Linux shell with the variables above available to the process, run

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python bot.py
```

On [CrateHost Discord bot hosting](https://cratehost.in/bot-hosting), select Python, install the dependencies from `requirements.txt` and use `python bot.py` as the start command.

## Run with Docker

The image runs as a non-root user. The flags pass through exported variables from the host.

```sh
docker build -t guild-bot .
docker run --rm -e DISCORD_TOKEN -e GUILD_ID -e SYNC_COMMANDS guild-bot
```

## Verify the deployment

On the first launch, look for **Synced guild commands** followed by **Connected as**. Test both commands, then remove the sync flag for subsequent launches. Keep one instance running.

If the bot connects but commands are missing, [check the registration scope and permissions](https://github.com/CrateHost-in/hosting-guides/blob/main/discord.md). Heartbeat latency measures the Gateway connection. Time slow command handlers separately.

Run `python -m unittest -v` after installing dependencies. The tests use mocked interactions and require no token.
