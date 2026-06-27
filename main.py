from aiogram import Bot, Dispatcher, types
import asyncio
import os

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def handler(message: types.Message):
    if message.text:
        await message.answer("Привет ❤️ Я Амур")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
