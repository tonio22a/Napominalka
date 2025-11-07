import telebot
from telebot import types
from config import TOKEN
import datetime
import time
import threading
from collections import defaultdict

bot = telebot.TeleBot(TOKEN)

# Словарь для хранения напоминаний
reminders = defaultdict(list)
# Счетчик для ID напоминаний
reminder_counter = 0

def checkrem():
    while True:
        datenow = datetime.datetime.now()

        for user_id, user_reminders in reminders.items():
            for reminder in user_reminders[:]:
                text, target_time = reminder
                if datenow >= target_time:
                    bot.send_message(user_id, f"🔔 Напоминание: {text}")
                    user_reminders.remove(reminder)
        time.sleep(1)

@bot.message_handler(func=lambda message: True)
def handle_message(msg):
    try:
        text = msg.text.lower()
        if 'минут' in text:
            num = int(''.join(filter(str.isdigit, text)))
            delay = datetime.timedelta(minutes=num)
            reminder_text = text.split('минут')[-1].strip()

        elif 'час' in text:
            num = int(''.join(filter(str.isdigit, text)))
            delay = datetime.timedelta(hours=num)
            reminder_text = text.split('час')[-1].strip()
            
        elif 'день' in text:
            num = int(''.join(filter(str.isdigit, text)))
            delay = datetime.timedelta(days=num)
            reminder_text = text.split('день')[-1].strip()
            
        else:
            bot.send_message(msg.chat.id, "❌ Укажите время: '30 минут текст' или '2 часа текст'")
            return
        
        now = datetime.datetime.now()
        target_time = now + delay
        if msg.chat.id not in reminders:
            reminders[msg.chat.id] = []

        # Форматируем время для ответа
        time_str = target_time.strftime("%H:%M:%S")

        bot.send_message(msg.chat.id, 
            f"✅ Напоминание установлено!\n"
            f"📋: {reminder_text}\n"
            f"⏰: {time_str}")
            

    except Exception as e:
            bot.send_message(msg.chat.id, "❌ Ошибка. Пример: '30 минут позвонить маме'")

threading.Thread(target=checkrem, daemon=True).start()

print("Бот запущен!")
bot.infinity_polling()