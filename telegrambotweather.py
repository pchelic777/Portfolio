import telebot
import requests

telegramtoken="8596920469:AAH9fwGIcYI4L8n7ta5VW7wI9MN52iSQck4"
bot=telebot.TeleBot(telegramtoken)
weatherapikey="e1fe7dcefe6a4260b2b151846262101" 

def get_weather(city):
    url=f'hhtp://api.weatherapi.com/v1/current.json?key={weatherapikey}&q&aqi=no'
    response=requests.get(url)
    if response.status_code==200:
        data=response.json()
        city_name=data['location']['name']
        temp=data['current']['temp_c']
        condition=data['current']['condition']['text']
        humidity=data['current']['humidity']
        wind_speed=data['current']['kph']
        return f"Погода в {city_name}:\nТемпература: {temp} градусов\nСостаяние:{condition}\nВлажность:{humidity}%\nВетер:{wind_speed} км/ч"
    else:
        return 'Не удалось получить данные о погоде.Проверьте правильность названия города'
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id,"Здраствуйте я бот для погоды.Напишите название города на английском, и я расскажу вам погоду в городе.")
@bot.message_handler(content_types=['text'])
def send_weather(message):
    try:
        city=message.text
        weather_report=get_weather(city)
        bot.reply_to(message,weather_report)
    except Exception as e:
        bot.reply_to(message,"Произошла ошибка.Попробуйте снова")

bot.polling()