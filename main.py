import asyncio
import logging
from aiogram import Bot, Dispatcher

from src.handlers import router


BOT_TOKEN = "9186729920:AAHNMd1hcg8McG6xztjF6T3DmkCcSivTdOQ"


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


async def main():
    dp.include_router(router)
    await dp.start_polling(bot)       # отправляет запросы на тг-сервер


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())         # для запуска бота


