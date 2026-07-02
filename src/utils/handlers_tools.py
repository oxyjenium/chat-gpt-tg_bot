import logging

from aiogram.types import Message


async def validate_text_message(message: Message) -> bool:
    if not message.text:
        await message.answer(
            text='❌ <b>Введите текстовое сообщение пожалуйста</b>'
        )
        return False
    return True


async def delete_kb_message(message: Message, msg_id: int):
    try:
        await message.bot.edit_message_reply_markup(
            chat_id=message.chat.id,
            message_id=msg_id,
            reply_markup=None
        )
    except:
        logging.info(f'❌ Ошибка при удалении сообщения: {msg_id} у пользователя: {message.from_user.id}')
