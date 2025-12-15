from aiogram.types import ReplyKeyboardMarkup,KeyboardButton


menu=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="regestratsiya")],
    [KeyboardButton(text="wikipediya"),KeyboardButton(text="natija"),]
],resize_keyboard=True,)


natija=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="natijalarimni ko'rish")],
    [KeyboardButton(text="natija olib tashlash"),KeyboardButton(text="natija kiritish"),],
    [KeyboardButton(text="orqaga")]
],resize_keyboard=True,)