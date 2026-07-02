import asyncio
import logging

from aiogram import Dispatcher, Bot
from aiogram.enums import ParseMode
from aiogram.types import BotCommandScopeDefault, BotCommandScopeChat, BotCommandScopeAllGroupChats
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession

from src.config import cfg
from src.handlers import routers
from src.database.connection import create_tables, close_db
from src.middlewares.database import DatabaseMiddleware


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

logger = logging.getLogger(__name__)
session = AiohttpSession(proxy=cfg.PROXY if cfg.USE_PROXY else None)


bot = Bot(
    token=cfg.BOT_TOKEN,
    session=session,
    default=DefaultBotProperties(
        parse_mode=ParseMode.HTML
    )
)


async def main():
    dp = Dispatcher()
    dp.include_routers(*routers)
    dp.message.outer_middleware(DatabaseMiddleware())
    dp.callback_query.outer_middleware(DatabaseMiddleware())
    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands(
            commands=cfg.USER_COMMANDS,
            scope=BotCommandScopeDefault()
        )
    for admin_id in cfg.ADMIN_LIST:
        try:
            await bot.set_my_commands(
                commands=cfg.ADMIN_COMMANDS,
                scope=BotCommandScopeChat(chat_id=admin_id)
            )
        except Exception as e:
            logger.warning(f'Failed to setup commands to user {admin_id}: {e}')
    await bot.set_my_commands(
        commands=[],
        scope=BotCommandScopeAllGroupChats()
    )
    try:
        await create_tables()
        await dp.start_polling(bot)
        logger.info("Bot started")
    finally:
        logger.info("Shutting down.")
        await close_db()
        await bot.session.close()
        

if __name__ == "__main__":
    asyncio.run(main())
