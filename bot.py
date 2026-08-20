import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "💫 С правилами чата можно ознакомиться здесь:\n"
        "📜 https://example.com"
    )

bot.infinity_polling()
