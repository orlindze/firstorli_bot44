import logging
from aiogram.types import BotCommand

logger = logging.getLogger(__name__)

async def set_commands(bot):
    commands = [
        BotCommand(command="start", description="Запуск бота"),
        BotCommand(command="help", description="Допомога"),
        BotCommand(command="add", description="Додати бійця"),
        BotCommand(command="list", description="Список бійців"),
        BotCommand(command="delete", description="Видалити бійця"),
        BotCommand(command="fight", description="Почати бій 50/50 між бійцями")
    ]
    await bot.set_my_commands(commands)