import logging

from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

import src.keyboards.admin as admin_kb

from src.actions import AdminCallback
from src.database.dal import UserDAL
from src.states.mailing import MailingStates
from src.filters.admin import IsAdmin
from src.utils.handlers_tools import delete_kb_message


logger = logging.getLogger(__name__)


router = Router()
router.message.filter(IsAdmin())
router.callback_query.filter(IsAdmin())


@router.callback_query(
    AdminCallback.filter(F.action == 'mailing')
)
async def mailing(callback: CallbackQuery, state: FSMContext):
    msg = await callback.message.edit_text(
        text='📝 <b>Введите текст</b> и при желании прикрепите 1 фото 📷 (ограничение текста с фото 1024 символа)',
        reply_markup=admin_kb.back_admin_menu_kb
    )
    
    await state.update_data(msg_id=msg.message_id)
    await state.set_state(MailingStates.waiting_for_data)
    

@router.message(MailingStates.waiting_for_data)
async def mailing_data(message: Message, state: FSMContext):
    state_data = await state.get_data()
    msg_id = state_data.get('msg_id')
        
    await delete_kb_message(message=message, msg_id=msg_id)
    
    text = message.html_text.strip()
    file_id = message.photo[-1].file_id if message.photo else None
    
    if file_id and len(text) > 1024:
        msg = await message.answer(
            text=f'❗️ <b>Текст слишком длинный для рассылки с фото.</b>\nМаксимальная длина текста с фото: <strong>1024 символа</strong>.\n\nЕсли вы хотите отправить длинный текст, отправьте его без фото.\nТекущая длина текста: {len(text)}',
            reply_markup=admin_kb.cancel_kb
        )
        await state.update_data(msg_id=msg.message_id)
        return
    
    await state.update_data(text=text, photo=file_id)
    
    if file_id:
        await message.answer_photo(
            photo=file_id,
            caption=text,
            reply_markup=admin_kb.send_mailing_kb
        )
    else:
        await message.answer(
            text=text,
            reply_markup=admin_kb.send_mailing_kb
        )
    
    await state.set_state(None)
    

@router.callback_query(
    AdminCallback.filter(F.action == 'send_mailing')
)
async def send_mailing(callback: CallbackQuery, state: FSMContext, session: AsyncSession):
    try:
        await callback.message.delete()
    except Exception:
        pass
    await callback.answer('Рассылка началась! Ожидайте')
    
    state_data = await state.get_data()
    photo = state_data.get('photo')
    text = state_data.get('text')
    
    users = await UserDAL.get_all_users(session=session)
    
    count=0
    for user in users:
        try:
            if photo:
                await callback.message.bot.send_photo(
                    chat_id=user.telegram_id,
                    photo=photo,
                    caption=text
                )
            else:
                await callback.message.bot.send_message(
                    chat_id=user.telegram_id,
                    text=text
                )
            count+=1
        except Exception as e:
            logger.warning(f"Failed to send mailing to user {user.telegram_id}: {e}")
        
    await callback.message.answer(
        text=f'✅ <strong>Рассылка завершена!</strong>\n<i>Сообщение было отправлено <strong>{count}</strong> пользователям.</i>',
        reply_markup=admin_kb.back_admin_menu_kb,
    )
    
    await state.clear()
