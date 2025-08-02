# bot/main.py

import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums.parse_mode import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config.env_loader import load_env
from bot.handlers import start, browse, sell, account, affiliate

# Load environment variables (.env file)
env = load_env()

# Create bot and dispatcher
bot = Bot(token=env['BOT_TOKEN'], parse_mode=ParseMode.HTML)
dp = Dispatcher(storage=MemoryStorage())  # You can switch to RedisStorage for production

# Register handlers
dp.include_routers(
    start.router,
    browse.router,
    sell.router,
    account.router,
    affiliate.router
)

# Start bot
async def main():
    logging.basicConfig(level=logging.INFO)
    print("✅ PromptPay Bot is running...")

    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.exception("❌ Bot stopped with error:", exc_info=e)

if __name__ == "__main__":
    asyncio.run(main())
