import telebot
from config import token
from extensions import Valuta, APIException

bot = telebot.TeleBot(token)

valuty = {
    "доллар": "USD",
    "евро": "EUR",
    "рубль": "RUB"
}

@bot.message_handler(commands=["start", "help"])
def start(message):
    text = "чтобы узнать цену валюты напишите в формате\n<валюта> <в какую валюту> <сумма>\nнапример доллар рубль 10\nкоманда /values покажет все валюты"
    bot.send_message(message.chat.id, text)

@bot.message_handler(commands=["values"])
def dengi(message):
    text = "доступные валюты:\n" + "\n".join(valuty.keys())
    bot.send_message(message.chat.id, text)

@bot.message_handler(content_types=["text"])
def poluchit_cenu(message):
    dela = message.text.lower().split()
    if len(dela) != 3:
        bot.send_message(message.chat.id, "Неверно введены данные")
        return
    base, quote, amount = dela
    if base not in valuty or quote not in valuty:
        bot.send_message(message.chat.id, "Неизвестная валюта")
        return
    try:
        amount = float(amount)
    except:
        bot.send_message(message.chat.id, "Сумма должна быть числом")
        return
    cena_result = Valuta.get_price(valuty[base], valuty[quote], amount)
    bot.send_message(message.chat.id, f"{amount} {base} = {cena_result} {quote}")

bot.polling()