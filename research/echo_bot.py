import logging
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
from dotenv import load_dotenv
import os

load_dotenv()
TELEGRAM_BOT_TOKEN=os.getenv("TELEGRAM_BOT_TOKEN")
# Configure logging
logging.basicConfig(level=logging.INFO)

# Initialize bot and dispatcher
bot = Bot(TELEGRAM_BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start", "help"])
async def command_start_handler(message: types.Message):
    """Send a welcome message when the '/start' or '/help' command is issued."""
    await message.reply("Hi! I'm Echo Bot!\nSend me any message and I'll echo it back to you.")

@dp.message_handler()
async def echo_handler(message: types.Message):
    """Echo the user's message."""
    await message.reply(message.text)

if __name__ == "__main__":
        # Start polling
    executor.start_polling(dp, skip_updates=True)