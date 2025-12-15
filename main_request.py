import requests
from datetime import datetime,timezone

api_key = 'place your api key from open weather'

def main_current_weather(city_name):
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric&lang=en'
    req = requests.get(url)
    get = req.json()
    
    main = get['weather'][0]['description']
    temp = get['main']['temp']
    windspeed = get['wind']['speed']
    
    return(f"Weather: {main}\nTemperature: {temp}°C\nWind Speed: {windspeed} m/s")


def forecast_weather(city_name):
    url = f'https://api.openweathermap.org/data/2.5/forecast?q={city_name}&appid={api_key}&units=metric&lang=en'
    response = requests.get(url)
    data = response.json()
    forecast_list = data["list"]

    today = datetime.now(timezone.utc).date()
    days = set()
    days_forecasts = {}

    for item in forecast_list:
        dt = datetime.fromtimestamp(item["dt"], tz=timezone.utc)
        date = dt.date()

        if date <= today:
            continue

        if date not in days:
            days.add(date)

            weather = item["weather"][0]
            main = weather["description"]
            temp = item["main"]["temp"]
            wind_speed = item["wind"]["speed"]
            day_name = dt.strftime("%A")

            days_forecasts[date] = {
                "day_name": day_name,
                "description": main,
                "temp": temp,
                "wind": wind_speed
            }

        if len(days_forecasts) == 5:
            break

    
    result = f"📅 5-Day Weather Forecast for {city_name}:\n\n"
    for date, info in days_forecasts.items():
        result += (
            f"{info['day_name']} ({date}):\n"
            f"  Weather: {info['description']}\n"
            f"  Temperature: {round(info['temp'])}°C\n"
            f"  Wind speed: {info['wind']} m/s\n\n"
        )

    return result

def air_popullation(city_name):
    coord_city = f'http://api.openweathermap.org/geo/1.0/direct?q={city_name}&limit=1&appid={api_key}'
    req = requests.get(coord_city)
    get = req.json()
    lat = get[0]['lat']
    lon = get[0]['lon']
    url =f'http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={api_key}'
    req1 = requests.get(url)
    get1 = req1.json()
    pollution = get1['list'][0]['main']['aqi']
    if pollution == 1:
        return('the air quality in this city is good!!')
    elif pollution == 2:
        return('the air quality is fair!!(acceptable)')
    elif pollution == 3:
        return('the air quality is moderate(not good not bad!!) ')
    elif pollution == 4:
        return('the air quality is poor !!!')
    elif pollution == 5:
        return('the air quality is very poor!!!!')
    