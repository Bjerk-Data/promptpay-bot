from aiogram import Router, types
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
import json

router = Router()

with open("lang/promptpay_en.json", encoding="utf-8") as f:
    lang = json.load(f)

@router.callback_query(lambda c: c.data == "browse")
async def browse_categories(callback: CallbackQuery):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=lang["category_chatgpt"], callback_data="cat_chatgpt")],
        [InlineKeyboardButton(text=lang["category_midjourney"], callback_data="cat_midjourney")],
        [InlineKeyboardButton(text=lang["category_seo"], callback_data="cat_seo")],
        [InlineKeyboardButton(text=lang["category_canva"], callback_data="cat_canva")],
        [InlineKeyboardButton(text=lang["category_trending"], callback_data="cat_trending")],
        [InlineKeyboardButton(text=lang["category_all"], callback_data="cat_all")]
    ])

    await callback.message.edit_text(
        text=lang["browse_choose_category"],
        reply_markup=keyboard
    )
    await callback.answer()