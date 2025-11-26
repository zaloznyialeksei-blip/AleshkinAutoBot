import telebot
from flask import Flask, request

TOKEN = "8028772930:AAHBMCojrt9h9faF1-SvtO524WG_siRNyPk"
bot = telebot.TeleBot(TOKEN)
server = Flask(__name__)

@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, "Бот работает")

@server.route("/" + TOKEN, methods=['POST'])
def getMessage():
    bot.process_new_updates([telebot.types.Update.de_json(request.stream.read().decode("utf-8"))])
    return "!", 200

@server.route("/")
def webhook():
    bot.remove_webhook()
    bot.set_webhook(url="https://<YOUR_REPLIT_OR_UPTIMEROBOT_DOMAIN>/" + TOKEN)
    return "Webhook set", 200

if __name__ == "__main__":
    server.run(host="0.0.0.0", port=5000)
