from aiogram import Router, types
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
import json

router = Router()

with open("lang/promptpay_en.json", encoding="utf-8") as f:
    lang = json.load(f)

@router.message(CommandStart())
async def start_handler(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=lang["button_browse"], callback_data="browse"),
            InlineKeyboardButton(text=lang["button_sell"], callback_data="sell")
        ],
        [
            InlineKeyboardButton(text=lang["button_account"], callback_data="account"),
            InlineKeyboardButton(text=lang["button_affiliate"], callback_data="affiliate")
        ]
    ])

    await message.answer(
        text=f"{lang['start_welcome']}\n\n{lang['start_options']}",
        reply_markup=keyboard
    )