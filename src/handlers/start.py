from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

import src.keyboards.start as start_kb

from src.database.dal import UserDAL


router = Router()
router.message.filter(F.chat.type == "private")


@router.message(CommandStart())
async def start_menu(message: Message, state: FSMContext, session: AsyncSession):
    await state.clear()

    user = await UserDAL.get_user(session=session, telegram_id=message.from_user.id)
    if not user:
        await UserDAL.add_user(
            session=session,
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            full_name=message.from_user.full_name,
        )
        
    text = (
        "<b>🤖 Привет! Я — бот для общения с ChatGPT</b>\n\n"
        "<i>Задавайте любые вопросы, и я отвечу с помощью искусственного интеллекта!</i>\n\n"
        "👇 <b>Чтобы начать, нажмите кнопку «Задать вопрос»</b> и напишите своё сообщение.\n\n"
        "🧠 <b>Важно:</b> вся история диалога сохраняется, поэтому бот помнит контекст беседы и может вести полноценный разговор.\n\n"
        "💬 <b>Просто начните печатать — и погрузитесь в мир умного общения!</b>"
    )

    await message.answer(
        text=text,
        reply_markup=start_kb.start_kb
    )
        