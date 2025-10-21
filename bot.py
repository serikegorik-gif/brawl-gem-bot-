# bot.py
# 🔹 Telegram Gem Shop Bot by ChatGPT
# Работает на Python + aiogram (v3)
# Установи: pip install aiogram

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import (
    Message, ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton
)
import asyncio

# === ВСТАВЬ СВОЙ ТОКЕН СЮДА ===
TOKEN = "8369701303:AAE1k5bVuHaHTRYKSmjcZblXDc_XvIfJPyo"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# === Главное меню (Reply клавиатура) ===
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛍 Магазин"), KeyboardButton(text="🎁 Ежедневные акции")],
        [KeyboardButton(text="👤 Профиль"), KeyboardButton(text="💰 Пополнить баланс")]
    ],
    resize_keyboard=True
)

# === Кнопки товаров (Inline клавиатура) ===
shop_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="😐 30 Gems 💎 (1💲)", callback_data="buy_30")],
    [InlineKeyboardButton(text="🙂 80 Gems 💎 (3.05💲)", callback_data="buy_80")],
    [InlineKeyboardButton(text="🤩 170 Gems 💎 (5.99💲)", callback_data="buy_170")],
    [InlineKeyboardButton(text="⚡ 360 Gems 💎 (14.99💲)", callback_data="buy_360")],
    [InlineKeyboardButton(text="🦾 2000 Gems 💎 (60.99💲) Ниже рынка❗📉", callback_data="buy_2000")]
])

# === Кнопки выбора оплаты ===
payment_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="💫 Telegram Stars", callback_data="pay_stars")],
    [InlineKeyboardButton(text="💎 USDT", callback_data="pay_usdt")],
    [InlineKeyboardButton(text="💳 MasterCard", callback_data="pay_card")]
])

# === Команда /start ===
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! 👋\n"
        f"Добро пожаловать в Gem Shop 💎\n\n"
        f"Выбери действие ниже:",
        reply_markup=main_menu
    )

# === Обработка кнопок меню ===
@dp.message(lambda m: m.text == "🛍 Магазин")
async def shop(message: Message):
    await message.answer("Выбери товар:", reply_markup=shop_menu)

@dp.message(lambda m: m.text == "🎁 Ежедневные акции")
async def daily(message: Message):
    await message.answer("🎉 Сегодняшняя акция:\nСкидка 10% на все товары!")

@dp.message(lambda m: m.text == "👤 Профиль")
async def profile(message: Message):
    await message.answer(
        f"👤 Профиль:\n"
        f"Имя: {message.from_user.first_name}\n"
        f"Баланс: 0💲\n"
        f"Покупок: 0"
    )

@dp.message(lambda m: m.text == "💰 Пополнить баланс")
async def balance(message: Message):
    await message.answer("💳 Чтобы пополнить баланс, выбери способ оплаты ниже:", reply_markup=payment_menu)

# === Обработка выбора товара ===
@dp.callback_query(lambda c: c.data.startswith("buy_"))
async def buy_item(callback: types.CallbackQuery):
    item = callback.data.split("_")[1]
    await callback.message.answer(
        f"Ты выбрал товар: {item} Gems 💎\n"
        f"Теперь выбери способ оплаты:",
        reply_markup=payment_menu
    )
    await callback.answer()

# === Обработка выбора способа оплаты ===
@dp.callback_query(lambda c: c.data.startswith("pay_"))
async def pay_method(callback: types.CallbackQuery):
    method = callback.data.split("_")[1]
    methods = {
        "stars": "💫 Telegram Stars",
        "usdt": "💎 USDT",
        "card": "💳 MasterCard"
    }
    await callback.message.answer(f"Вы выбрали оплату через {methods[method]}. 💰\n(Пока оплата не активна)")
    await callback.answer()

# === Запуск ===
async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())