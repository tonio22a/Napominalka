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

