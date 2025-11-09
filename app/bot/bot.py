import asyncio
import logging
import os
import sys

from dotenv import load_dotenv
from exceptions import MissingEnvVariableError, WrongApiAnswerError
from telebot.async_telebot import AsyncTeleBot
from telebot.asyncio_storage import StateStorageBase

load_dotenv()

# Логер
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
stream_handler = logging.StreamHandler(sys.stdout)
stream_handler.setFormatter(formatter)
logger.addHandler(stream_handler)

# Телеграм бот
storage = StateStorageBase()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
bot = AsyncTeleBot(token=TOKEN, state_storage=storage)
API_URL = os.getenv("API_URL")


async def check_env():
    """Проверка наличия переменных окружения."""
    env_vars = {"TELEGRAM_BOT_TOKEN": TOKEN, "API_URL": API_URL}
    missing_env_vars = [key for key, value in env_vars.items() if value is None]

    if missing_env_vars:
        message = f"Отсутствуют переменные окружения: {', '.join(missing_env_vars)}."
        logger.critical(message)
        raise MissingEnvVariableError(message)

    logger.info("Переменные окружения найдены.")


async def check_api():
    """Проверка работоспособности API."""
    import aiohttp
    import asyncio

    for attempt in range(5):  # 5 попыток
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{API_URL}", timeout=5) as response:
                    if response.status == 200:
                        logger.info("API работает.")
                        return
                    else:
                        logger.warning(f"API вернул статус {response.status}, попытка {attempt + 1}")
        except Exception as e:
            logger.warning(f"Попытка {attempt + 1} не удалась: {e}")
            if attempt < 4:
                await asyncio.sleep(5)

    raise WrongApiAnswerError("API недоступен после 5 попыток.")


async def main():
    try:
        await check_env()
        await check_api()
        logger.info("Город засыпает, просыпается бот!")
        await bot.polling(none_stop=True, interval=1)
    except Exception as e:
        logger.error(f"Ошибка: {e}")
        logger.info("Перезапуск через 20 секунд...")
        await asyncio.sleep(20)


if __name__ == "__main__":
    asyncio.run(main())
