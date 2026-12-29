import unittest
from unittest.mock import AsyncMock

from bot import Bot, format_status, ping


class TestBot(unittest.IsolatedAsyncioTestCase):
    def test_commands(self):
        bot = Bot(123)
        self.assertEqual(
            {c.name for c in bot.tree.get_commands(guild=bot.guild)}, {"ping", "status"}
        )
        self.assertFalse(bot.intents.message_content)

    def test_status(self):
        self.assertEqual(
            format_status(3720, 0.032), "Uptime 1h 2m | Gateway heartbeat 32 ms"
        )
        self.assertIn("pending", format_status(0, float("nan")))

    async def test_ping(self):
        interaction = AsyncMock()
        await ping.callback(interaction)
        interaction.response.send_message.assert_awaited_once_with(
            "Pong", ephemeral=True
        )
