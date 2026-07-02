from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from src.actions import AdminCallback


admin_menu_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="📊 Статистика",
                callback_data=AdminCallback(
                    action="stats"
                ).pack()
            )
        ],
        [
            InlineKeyboardButton(
                text='📢 Рассылка',
                callback_data=AdminCallback(
                    action='mailing'
                ).pack()
            )
        ]
    ]
)

stats_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🔄 Обновить",
                callback_data=AdminCallback(
                    action="update_stats"
                ).pack()
            )
        ],
        [
            InlineKeyboardButton(
                text="◀️ Назад",
                callback_data=AdminCallback(
                    action="menu"
                ).pack()
            )
        ]
    ]
)


back_admin_menu_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text='⬅️ Назад',
                callback_data=AdminCallback(
                    action='menu'
                ).pack()
            )
        ]
    ]
)


cancel_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text='❌ Отмена',
                callback_data=AdminCallback(
                    action='menu'
                ).pack(),
                style='danger'
            )
        ]
    ]
)


send_mailing_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text='📢 Отправить рассылку',
                callback_data=AdminCallback(
                    action='send_mailing'
                ).pack(),
                style='success'
            )
        ],
        [
            InlineKeyboardButton(
                text='⬅️ Назад',
                callback_data=AdminCallback(
                    action='menu'
                ).pack()
            )
        ]
    ]
)
