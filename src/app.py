import base
import telebot
import api as cc
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

def create_main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard = True)
    markup.add(KeyboardButton('/talk'), KeyboardButton('/us'), KeyboardButton('/help'))
    return markup

bot = telebot.TeleBot(base.TOKEN)

@bot.message_handler(commands=['start'])
def send_messade(message):
    bot.send_message(message.chat.id,'welcom to our bot \n for help choose /help from menu', reply_markup = create_main_menu())

@bot.message_handler(commands=['help'])
def send_ma(mssage):
    bot.reply_to(mssage,'hi, if you want to have converstion with our AI_chatbot, select /talk from menu\nBe patient,' \
    ' it may take a few seconds for Llama to respond.\nSelect /us for contact details or about us. ')


@bot.message_handler(commands=['talk'])
def talk_to(message):
    msg = bot.send_message(message.chat.id,"How can I help you?")
    bot.register_next_step_handler(msg, get_anwser)

def get_anwser(message):
    global prompt
    prompt = message.text
    try:
        answer = cc.call_llama('llama3.2', prompt)['response']
        msg = answer if isinstance(answer, str) else answer.get('response', 'Error: No response from Llama')
    except:
        msg = f"Error: Failed to get response from Llama"
    bot.send_message(message.chat.id , f'{msg} \n if you want to talk the Llama again , select /talk again')

@bot.message_handler(commands = ['us'])
def menu(message):
    key_markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = telebot.types.KeyboardButton('back')
    item2 = telebot.types.KeyboardButton('contact us')
    item3 = telebot.types.KeyboardButton('about us')
    key_markup.add(item1, item2, item3)
    bot.send_message(message.chat.id,'choose item', reply_markup = key_markup)


@bot.message_handler(func = lambda message : True)
def handel_message(message):

    if message.text == 'about us':
        bot.reply_to(message, "You are using one of Iliya's bots. We aim to provide helpful tools for everyday use!")
        
    elif message.text == 'contact us':
        key_markup = telebot.types.InlineKeyboardMarkup(row_width = 1)
        botton1 = telebot.types.InlineKeyboardButton('Telegram', url = 'https://t.me/iliya_12344')
        botton2 = telebot.types.InlineKeyboardButton('Instagram', url = 'https://instagram.com/iliyakh177')
        key_markup.add(botton1, botton2)
        bot.send_message(message.chat.id,'Telegram : @iliya_12344 \n Instagram : @iliyakh177 \n Email : iliyakh660@gmail.com', reply_markup = key_markup)

    elif message.text == 'back':
        key_markup = telebot.types.ReplyKeyboardMarkup()
        bot.send_message(message.chat.id, ' back to menu', reply_markup = create_main_menu())

    else:
        bot.send_message(message.chat.id,"I didn't understand that. Please use the menu or type /help.")


if __name__ == '__main__':
    print('bot created')
    bot.infinity_polling()
