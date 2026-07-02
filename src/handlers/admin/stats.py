from aiogram import Router, F
from aiogram.types import CallbackQuery

from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession

import src.keyboards.admin as admin_kb

from src.actions import AdminCallback
from src.database.dal import StatsDAL
from src.filters.admin import IsAdmin


router = Router()
router.callback_query.filter(IsAdmin())


@router.callback_query(
    AdminCallback.filter(F.action == "stats")
)
async def admin_stats_callback(callback: CallbackQuery, session: AsyncSession):
    now = datetime.now()
    total_users = await StatsDAL.count_users(session=session)
    new_today = await StatsDAL.count_new_users_since(session=session, since=now - timedelta(days=1))
    new_week = await StatsDAL.count_new_users_since(session=session, since=now - timedelta(days=7))
    total_messages = await StatsDAL.count_messages(session=session)
    avg_per_user = total_messages / total_users if total_users else 0

    text = (
        "📊 <b>Статистика</b>\n\n"
        f"👥 <b>Пользователи:</b> {total_users}\n"
        f"   ├ сегодня: {new_today}\n"
        f"   └ за 7 дней: {new_week}\n\n"
        f"💬 <b>Сообщения:</b> {total_messages}\n"
        f"   └ в среднем на пользователя: {avg_per_user:.1f}"
    )
    
    await callback.message.edit_text(
        text=text,
        reply_markup=admin_kb.stats_kb
    )
    

@router.callback_query(
    AdminCallback.filter(F.action == "update_stats")
)
async def admin_stats_callback(callback: CallbackQuery, session: AsyncSession):
    now = datetime.now()
    total_users = await StatsDAL.count_users(session=session)
    new_today = await StatsDAL.count_new_users_since(session=session, since=now - timedelta(days=1))
    new_week = await StatsDAL.count_new_users_since(session=session, since=now - timedelta(days=7))
    total_messages = await StatsDAL.count_messages(session=session)
    avg_per_user = total_messages / total_users if total_users else 0

    text = (
        "📊 <b>Статистика</b>\n\n"
        f"👥 <b>Пользователи:</b> {total_users}\n"
        f"   ├ сегодня: {new_today}\n"
        f"   └ за 7 дней: {new_week}\n\n"
        f"💬 <b>Сообщения:</b> {total_messages}\n"
        f"   └ в среднем на пользователя: {avg_per_user:.1f}"
    )
    
    try:
        await callback.message.edit_text(
            text=text,
            reply_markup=admin_kb.stats_kb
        )
    except:
        await callback.answer()
