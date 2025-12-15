import telebot
from telebot.types import ReplyKeyboardMarkup,ReplyKeyboardRemove
import pytz
from main_request import *



API_TOKEN = '7139019632:AAG9CANQr__bar7E6ezo517VZWMT2IpQJKs'
bot = telebot.TeleBot(API_TOKEN)

def weather(city_name):
    return main_current_weather(city_name)

def forecast(city_name):
    return forecast_weather(city_name)

def airpolution(city_name):
    return air_popullation(city_name)

def listener(messages):
    for m in messages:
        if m.content_type == 'text':
            irantz = pytz.timezone('Asia/Tehran')
            dt = datetime.fromtimestamp(m.date, tz=timezone.utc)
            dt_iran = dt.astimezone(irantz)
            time_str = dt_iran.strftime('%Y-%m-%d -- %H:%M:%S')
            print(str(m.chat.username) + '--' + str(m.chat.id) + '--', time_str, ':', m.text)
            
bot.set_update_listener(listener)

@bot.message_handler(commands = ['start'])
def introduction(message):
    cid = message.chat.id
    first_name = message.chat.first_name
    keyboard = ReplyKeyboardMarkup()
    keyboard.add('MAIN WEATHER 🌤\n(STATUS,TEMPERATUE,WIND SPEED)')
    keyboard.add('5-DAYS FORECAST🌤👀\n(STATUS,TEMPERATUE,WIND SPEED)')
    keyboard.add('AIR POLLUTION😷\n(ELEMENTS IN THE AIR)')
    bot.send_message(cid,f'Hello {first_name} welcome\ntap on /help for options or use buttons!!',reply_markup=keyboard)

@bot.message_handler(commands=['help'])
def options(message):
    cid = message.chat.id
    bot.send_message(cid,
        "Here are the available services:\n"
        "/main - Current weather (status, temperature, wind speed)\n"
        "/forecast - 5-day forecast (status, temperature, wind speed)\n"
        "/air_pollution - (elements in air)\n"
        "Hope you enjoy!!"
    )
    
@bot.message_handler(commands= ['main'])
def main_weather(message):
    cid = message.chat.id
    bot.send_message(cid, "Please enter your city:")
    bot.register_next_step_handler(message, process_city_name)
def process_city_name(message):
    cid = message.chat.id
    city = message.text 
    result = weather(city)
    bot.send_message(cid, result )

@bot.message_handler(commands= ['forecast'])
def main_weather(message):
    cid = message.chat.id
    bot.send_message(cid, "Please enter your city:")
    bot.register_next_step_handler(message, process_city_name1)
def process_city_name1(message):
    cid = message.chat.id
    city = message.text 
    result1  = forecast(city)
    bot.send_message(cid, result1 )

@bot.message_handler(commands= ['air_pollution'])
def main_weather(message):
    cid = message.chat.id
    bot.send_message(cid, "Please enter your city:")
    bot.register_next_step_handler(message, process_city_name2)
def process_city_name2(message):
    cid = message.chat.id
    city = message.text 
    result2  = airpolution(city)
    bot.send_message(cid, result2)

@bot.message_handler(func = lambda message : message.text == 'MAIN WEATHER 🌤\n(STATUS,TEMPERATUE,WIND SPEED)')
def main_weather(message):
    cid = message.chat.id
    bot.send_message(cid, "Please enter your city:")
    bot.register_next_step_handler(message, process_city_name)
def process_city_name(message):
    cid = message.chat.id
    city = message.text 
    result = weather(city)
    bot.send_message(cid, result )

@bot.message_handler(func = lambda message : message.text == '5-DAYS FORECAST🌤👀\n(STATUS,TEMPERATUE,WIND SPEED)')
def main_weather(message):
    cid = message.chat.id
    bot.send_message(cid, "Please enter your city:")
    bot.register_next_step_handler(message, process_city_name1)
def process_city_name1(message):
    cid = message.chat.id
    city = message.text 
    result1  = forecast(city)
    bot.send_message(cid, result1 )

@bot.message_handler(func = lambda message : message.text == 'AIR POLLUTION😷\n(ELEMENTS IN THE AIR)')
def main_weather(message):
    cid = message.chat.id
    bot.send_message(cid, "Please enter your city:")
    bot.register_next_step_handler(message, process_city_name2)
def process_city_name2(message):
    cid = message.chat.id
    city = message.text 
    result2  = airpolution(city)
    bot.send_message(cid, result2 )

@bot.message_handler(func= lambda message : True)
def echo_message(message):
    cid = message.chat.id
    bot.send_message(cid,'please use our options in /help !!')

bot.infinity_polling()
