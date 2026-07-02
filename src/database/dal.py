from sqlalchemy import func, delete
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession

from datetime import datetime

from src.database.models import User, Message


class UserDAL:
    async def update_activity(session: AsyncSession, user_id: int):
        result = await session.execute(select(User).where(User.telegram_id == user_id))
        user = result.scalars().one_or_none()
        if user:
            user.last_activity = datetime.now()

    async def add_user(session: AsyncSession, telegram_id: int, username: str = None, full_name: str = None):
        user = User(telegram_id=telegram_id, username=username, full_name=full_name)
        session.add(user)
        await session.flush()
        return user

    async def get_user(session: AsyncSession, telegram_id: int):
        result = await session.execute(select(User).where(User.telegram_id == telegram_id))
        return result.scalars().one_or_none()
    
    async def get_all_users(session: AsyncSession):
        result = await session.execute(select(User))
        return result.scalars().all()


class DialogDAL:
    async def add_message(session: AsyncSession, user_id: int, role: str, content: str):
        message = Message(user_id=user_id, role=role, content=content)
        session.add(message)
        await session.flush()
        return message

    async def get_history(session: AsyncSession, user_id: int, limit: int):
        result = await session.execute(
            select(Message)
            .where(Message.user_id == user_id)
            .order_by(Message.created_at.desc(), Message.id.desc())
            .limit(limit)
        )
        messages = result.scalars().all()
        return list(reversed(messages))

    async def clear_history(session: AsyncSession, user_id: int):
        await session.execute(delete(Message).where(Message.user_id == user_id))


class StatsDAL:
    async def count_users(session: AsyncSession) -> int:
        result = await session.execute(select(func.count(User.id)))
        return result.scalar_one()

    async def count_new_users_since(session: AsyncSession, since: datetime) -> int:
        result = await session.execute(
            select(func.count(User.id)).where(User.registered_at >= since)
        )
        return result.scalar_one()

    async def count_messages(session: AsyncSession) -> int:
        result = await session.execute(select(func.count(Message.id)))
        return result.scalar_one()
