import logging

from aiogram.dispatcher.middlewares.base import BaseMiddleware

from src.database.dal import UserDAL
from src.database.connection import async_session


class DatabaseMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        async with async_session() as session:
            data['session'] = session
            await UserDAL.update_activity(session=session, user_id=event.from_user.id)
            try:
                result = await handler(event, data)
                await session.commit()
                return result
            except Exception as e:
                logging.error(f"Необработанное исключение в хендлере, откат транзакции: {e}")
                await session.rollback()
                raise
