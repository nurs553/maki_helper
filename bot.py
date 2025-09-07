from aiogram import Bot, Dispatcher, executor, types

API_TOKEN = "8334049910:AAH1SPfCAXAXkdsf0mSh7FNFVn65olEa6rs"

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# /start
@dp.message_handler(commands=["start"])
async def start_cmd(message: types.Message):
    await message.answer(
        "👋 Привет! Я Maki Helper.\n"
        "Я помогу тебе узнать правила, список админов и многое другое.\n"
        "Набери /help чтобы увидеть команды."
    )

# /help
@dp.message_handler(commands=["help"])
async def help_cmd(message: types.Message):
    await message.answer(
        "📌 Доступные команды:\n\n"
        "/start - Приветствие\n"
        "/rules - Правила чата\n"
        "/admins - Список админов\n"
        "/diamonds - Кто пополняет алмазы\n"
        "/status - Проверить статус"
    )

# /rules
@dp.message_handler(commands=["rules"])
async def rules_cmd(message: types.Message):
    await message.answer("""🗓 Правила чата

•ᴨᴩᴀʙиᴧᴀ чᴀᴛᴀ ᴍᴀᴋɪ | ᴍʟʙʙ🫶🏻
•ᴨᴩощу ᴋᴀждоᴦо ᴄобᴧюдᴀᴛь ᴨᴩᴀʙиᴧᴀ чᴀᴛᴀ!!!

(тут полный текст твоих правил)
""")

# /admins
@dp.message_handler(commands=["admins"])
async def admins_cmd(message: types.Message):
    await message.answer("👮‍♂️ Администраторы чата:\nОсновной: @jaigana_nurs\nДополнительный: @ShiroNaventiX")

# /diamonds
@dp.message_handler(commands=["diamonds"])
async def diamonds_cmd(message: types.Message):
    await message.answer("💎 Алмазы пополняет: @kvnv77")

# /status
@dp.message_handler(commands=["status"])
async def status_cmd(message: types.Message):
    await message.answer("✅ Ты успешно в чате и прошёл проверку!")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
