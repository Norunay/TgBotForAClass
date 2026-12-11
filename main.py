import os
import asyncio
import logging

from dotenv import  load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

load_dotenv()
TOKEN = os.getenv('TOKEN')
dp = Dispatcher()

@dp.message(CommandStart())
async def starter(m: Message):
    await m.answer('Yo! /tellmeajoke')
@dp.message(Command('tellmeajoke'))
async def tell_ajoke(m: Message):
    await m.answer('Kolobok povesilsa')

async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)
if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())