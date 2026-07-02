from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


start_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="Задать вопрос"
            )
        ]
    ],
    resize_keyboard=True
)
