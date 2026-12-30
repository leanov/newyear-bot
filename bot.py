import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
import os
BOT_TOKEN = os.environ.get("9246878123:AAEqPZr0S5mm6FziI-cjmhKjV-DbldTRmJ8")

# ⬇️ СЮДА ВСТАВЬ ССЫЛКУ из шага 2 (обязательно с https://)
APP_URL = "https://leanov.github.io/newyear/"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💌 Отправь своей любимой", web_app=WebAppInfo(url=APP_URL))]
    ])
    await message.answer(
        "🎄✨ С НОВЫМ ГОДОМ! ✨🎄\n\n"
        "У меня для тебя кое-что есть. Нажми на кнопку ниже 👇",
        reply_markup=kb
    )

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

try:
    asyncio.run(main())
except (KeyboardInterrupt, SystemExit):
    print("Бот остановлен.")
