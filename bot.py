
import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "👋 Привет!\n\n"
        "Доступные команды:\n"
        "/com1\n"
        "/com2\n"
        "/com4"
    )

@dp.message(Command("com1"))
async def com1_handler(message: types.Message):
    await message.answer("http://t.me/send?start=IV8YPXrpxdh9")

@dp.message(Command("com2"))
async def com2_handler(message: types.Message):
    await message.answer("http://t.me/send?start=IVllEglJE5ii")

@dp.message(Command("com4"))
async def com4_handler(message: types.Message):
    await message.answer("http://t.me/send?start=IV6zBJsFHNTn")

@dp.message()
async def auto_reply(message: types.Message):
    await message.answer("Спасибо за сообщение 👍")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
