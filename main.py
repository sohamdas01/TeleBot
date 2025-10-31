# from aiogram import Bot, Dispatcher, types
# from aiogram.utils import executor
# from dotenv import load_dotenv
# import os
# import openai
# import sys

# load_dotenv()
# openai.api_key = os.getenv("OPENAI_API_KEY")

# TELEGRAM_BOT_TOKEN=os.getenv("TELEGRAM_BOT_TOKEN")

# class Reference:
#     def __init__(self)->None:
#         self.reference=""

# reference=Reference()
# model_name="gpt-3.5-turbo"

# #Initialize bot and dispatcher

# bot = Bot(TELEGRAM_BOT_TOKEN)
# dp = Dispatcher(bot)

# def clear_past():
#     """Clear the past conversation reference."""
#     reference.reference=""

# @dp.message_handler(commands=["clear"])
# async def command_clear_handler(message: types.Message):
#     """Clear the past conversation reference when the '/clear' command is issued."""
#     clear_past()
#     await message.reply("Past conversation cleared.")

# @dp.message_handler(commands=["start"])
# async def command_start_handler(message: types.Message):
#     """Send a welcome message when the '/start' command is issued."""
#     await message.reply("Hi! I'm TeleBot!\nSend me any message and I'll respond to your questions.")

# @dp.message_handler(commands=["help"])
# async def command_help_handler(message: types.Message):
#     """Send a help message when the '/help' command is issued."""
#     await message.reply("I'm here to help you! Just send me a message and I'll do my best to assist you.")

# @dp.message_handler()
# async def gpt_handler(message: types.Message):
#     """Handle incoming messages and respond using OpenAI's GPT model."""
#     user_message = message.text
#     prompt = f"{reference.reference}\nUser: {user_message}\nAI:"
    
#     try:
#         response = openai.ChatCompletion.create(
#             model=model_name,
#             messages=[
#                 {"role": "system", "content": "You are a helpful assistant."},
#                 {"role": "user", "content": prompt}
#             ],
#             max_tokens=150,
#             n=1,
#             stop=None,
#             temperature=0.7,
#         )
#         ai_message = response.choices[0].message['content'].strip()
        
#         # Update the conversation reference
#         reference.reference += f"\nUser: {user_message}\nAI: {ai_message}"
        
#         await message.reply(ai_message)
#     except Exception as e:
#         await message.reply("Sorry, I couldn't process your request at the moment.")
#         print(f"Error: {e}", file=sys.stderr)

# if __name__ == "__main__":
#     executor.start_polling(dp, skip_updates=True) 

    
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
from dotenv import load_dotenv
import os
import sys
from groq import Groq

# Load environment variables
load_dotenv()
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Configure logging
logging.basicConfig(level=logging.INFO)

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

# Initialize bot and dispatcher
bot = Bot(TELEGRAM_BOT_TOKEN)
dp = Dispatcher(bot)

# Simple conversation memory
class Reference:
    def __init__(self):
        self.reference = ""

reference = Reference()
model_name = "llama-3.1-8b-instant"  # free model on Groq

def clear_past():
    reference.reference = ""

@dp.message_handler(commands=["clear"])
async def clear_handler(message: types.Message):
    clear_past()
    await message.reply(" Conversation cleared!")

@dp.message_handler(commands=["start"])
async def start_handler(message: types.Message):
    await message.reply("Hi! I'm your free AI bot using Llama 3 via Groq.\nSend me a message!")

@dp.message_handler()
async def chat_handler(message: types.Message):
    user_text = message.text
    prompt = f"{reference.reference}\nUser: {user_text}\nAI:"

    try:
        completion = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": "You are a friendly and concise assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=200,
            temperature=0.7,
        )

        ai_message = completion.choices[0].message.content.strip()
        reference.reference += f"\nUser: {user_text}\nAI: {ai_message}"

        await message.reply(ai_message)

    except Exception as e:
        print("Error:", e, file=sys.stderr)
        await message.reply(" Sorry, something went wrong while contacting Groq API.")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)

