import telebot
from telebot import types
from config import TOKEN
import datetime
import threading
import time
from collections import defaultdict

bot = telebot.TeleBot(TOKEN)


# Словарь для хранения напоминаний
reminders = defaultdict(list)
# Счетчик для ID напоминаний
reminder_counter = 0


@bot.message_handler(commands=['start'])
def send_welcome(message):

    markup = types.InlineKeyboardMarkup()
    datenowbutton = types.InlineKeyboardButton('📅 Нынешняя дата', callback_data='date_now')

    markup.add(datenowbutton)
    
    bot.send_message(
        message.chat.id,
        '''
        🕑 Добро пожаловать! Я - бот для напоминаний! \n\n🟠 Формат: время + текст

  ☝️ Примеры:
  "30 минут позвонить маме"
  "2 часа сделать уроки"
  "1 день оплатить счет"''',
        reply_markup=markup
    )

# Нынешняя дата
@bot.callback_query_handler(func=lambda call: call.data == 'date_now')
def handle_callback(call):
    current_time = datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    bot.answer_callback_query(call.id, f"Текущее время: {current_time}")
    bot.send_message(call.message.chat.id, f"🕐 Текущее время: {current_time}")


if __name__ == '__main__':
    print('Бот запущен...')
    bot.infinity_polling()