import logging

from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

import src.keyboards.start as start_kb

from src.config import cfg
from src.states.chat import ChatStates
from src.database.dal import UserDAL, DialogDAL
from src.utils.openai_client import ask
from src.utils.handlers_tools import validate_text_message


router = Router()
router.message.filter(F.chat.type == "private")


async def generate_reply(session: AsyncSession, user_id: int, text: str) -> str:
    history = await DialogDAL.get_history(session=session, user_id=user_id, limit=cfg.HISTORY_LIMIT)

    messages = [{"role": "system", "content": cfg.SYSTEM_PROMPT}]
    messages += [{"role": m.role, "content": m.content} for m in history]
    messages.append({"role": "user", "content": text})

    return await ask(messages)


@router.message(Command("reset"))
async def reset_dialog(message: Message, state: FSMContext, session: AsyncSession):
    user = await UserDAL.get_user(session=session, telegram_id=message.from_user.id)
    
    await DialogDAL.clear_history(session=session, user_id=user.id)
    
    await message.answer(
        text="История диалога очищена.",
        reply_markup=start_kb.start_kb
    )
    
    await state.clear()


@router.message(F.text == 'Задать вопрос')
async def ask_question_button(message: Message, state: FSMContext):
    await message.answer(
        text="Напишите ваш вопрос:"
    )
    
    await state.set_state(ChatStates.waiting_for_question)


@router.message(ChatStates.waiting_for_question)
async def chat_with_openai(message: Message, state: FSMContext, session: AsyncSession):
    if not await validate_text_message(message=message):
        return
    
    user = await UserDAL.get_user(session=session, telegram_id=message.from_user.id)

    try:
        reply = await generate_reply(session=session, user_id=user.id, text=message.text)
    except Exception as e:
        logging.error(f"Ошибка при обращении к OpenAI: {e}")
        await message.answer(
            text="Не получилось получить ответ, попробуйте ещё раз позже.",
            reply_markup=start_kb.start_kb
        )
        await state.clear()
        return

    await DialogDAL.add_message(session=session, user_id=user.id, role="user", content=message.text)
    await DialogDAL.add_message(session=session, user_id=user.id, role="assistant", content=reply)

    await message.answer(
        text=reply
    )
    
    await state.clear()


@router.message(F.text)
async def prompt_to_use_button(message: Message):
    await message.answer(
        text='Нажмите «Задать вопрос», чтобы задать вопрос.',
        reply_markup=start_kb.start_kb
    )
