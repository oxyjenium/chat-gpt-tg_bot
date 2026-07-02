from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command

import src.keyboards.admin as admin_kb

from src.actions import AdminCallback
from src.filters.admin import IsAdmin


router = Router()
router.message.filter(F.chat.type == "private", IsAdmin())
router.callback_query.filter(IsAdmin())


@router.message(Command("admin"))
async def admin_menu(message: Message):
    await message.answer(
        text='🔧 <b>Админ-панель</b>',
        reply_markup=admin_kb.admin_menu_kb
    )


@router.callback_query(
    AdminCallback.filter(F.action == "menu")
)
async def admin_menu_callback(callback: CallbackQuery):
    await callback.message.edit_text(
        text='🔧 <b>Админ-панель</b>',
        reply_markup=admin_kb.admin_menu_kb
    )
