from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command


from src.keybords import reply_buttons, inline_buttons


router = Router()


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        f"Привет! Выбери язык:",
        reply_markup=reply_buttons
    )




@router.message(F.text == 'Python')
async def python_info(message: Message):
    await message.answer("Python - простой язык для ботов,, сайтов и анализа данных.")


@router.message(F.text == 'Java')
async def java_info(message: Message):
    await message.answer("Java — язык для Android-приложений и крупных серверных систем.")


@router.message(F.text == 'JavaScript')
async def javascript_info(message: Message):
    await message.answer("JavaScript — язык, который делает сайты интерактивными.")


@router.message(Command("docs"))
async def start(message: Message):
    await message.answer(
        f"Выбери язык, чтобы перейти к официальной документации:",
        reply_markup=inline_buttons
    )




# @router.message(CommandStart())
# async def cmd_start(message: Message):
#     await message.answer(
#         f"Привет, {message.from_user.full_name}! Я твой бот.",
#         reply_markup=reply_buttons
#     )
#     print(f"команду старт вызвал ползователь  {message.from_user.full_name}")


# @router.message(Command("help"))
# async def cmd_help(message: Message):
#     await message.answer(
#         f"/start -  приветствие по имени\n"
#         f"/help - показать все команды",
#         reply_markup=inline_buttons
#     )

# @router.callback_query(F.data == "start_quiz")
# async def quiz_start(callback: CallbackQuery):
#     await callback.answer("Начинаем игру!!!", show_alert=True)
#     await callback.message.answer("Старт!!!!")
  


# @router.message(F.text.lower() == 'группа')
# async def cmd_group(message: Message):
#     await message.answer("Твоя группа 72-1!")


# @router.message(F.text.lower() == 'корзина')
# async def cmd_group(message: Message):
#     await message.answer("Вот твоя корзина! ЛОВИ!!!")


# #  Эхо  - повторяем любое сообщение (ВСЕГДА последний!)
# @router.message()
# async def echo(message: Message):
#     await message.answer(f'Ты написал: {message.text}')