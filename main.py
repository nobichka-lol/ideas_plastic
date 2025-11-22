import telebot
import random 

bot = telebot.TeleBot(".")

ideas = [
    "сделать лейку из бутылки",
    "сделать органайзер",
    "сделать вазу",
    "сделать место для хранения маленьких вещей" ,
]
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "привет! напиши /idea и я дам идею поделки из пластика")

@bot.message_handler(commands=['idea'])
def send_idea(message):
    idea = random.choice(ideas)
    bot.send_message(message.chat.id, "Вот идея:" + idea)

bot.polling()
