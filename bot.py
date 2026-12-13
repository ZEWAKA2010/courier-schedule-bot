import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import (
    FSInputFile,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    WebAppInfo,
)

# Вставь свой токен от BotFather внутри кавычек:
TOKEN = "9264688690:AAFQNoct-UVX7umt5M-3o07ckKx34rsUquc"

# Твоя ссылка на сайт с Netlify:
WEB_APP_URL = "https://friendly-alpaca-c79fe8.netlify.app/"

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    # Делаем кнопку под сообщением
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Открыть приложение",
                    web_app=WebAppInfo(url=WEB_APP_URL),
                )
            ]
        ]
    )

    # Берём картинку из папки
    photo = FSInputFile("banner.jpg")

    # Отправляем картинку, текст и кнопку
    await message.answer_photo(
        photo=photo,
        caption="Приветствуем в нашем боте! Чтобы продолжить, нажмите кнопку ниже.",
        reply_markup=keyboard,
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())