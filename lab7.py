import requests
import os


def get_weather():
    try:
        api_key = os.environ.get('WEATHER_API_KEY')
        if not api_key:
            return 'API-ключ не найден'
        city_name = input('Введите название города: ')
        URL = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            'q': city_name,
            'appid': api_key,
            'units': 'metric',  
            'lang': 'ru'
        }
        response = requests.get(URL, params=params)
        data = response.json()
        city = data['name']
        country = data['sys']['country']
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        description = data['weather'][0]['description']
        res = f'Погода в городе {city}, {country}\n \
            Температура: {temp}°C\n \
            Влажность: {humidity}%\n \
            Давление: {pressure} гПа\n \
            Описание: {description}'
        return res
    except requests.ConnectionError:
        return 'Ошибка подключения к интернету'
        

print(get_weather())


def get_news():
    api_key = os.environ.get('NEWS_API_KEY')
    if not api_key:
        return 'API-ключ не найден'
    try:
        search = input('Введите кодовое слово: ')
        URL = "https://newsapi.org/v2/everything"
        params = {
            'q': search,
            'apiKey': api_key,
            'sortBy': 'publishedAt',
            'pageSize': 3,
            'language': 'en'
        }
        response = requests.get(URL, params=params, timeout=30)
        data = response.json()
        articles = data.get('articles', [])
        res = ''
        if not articles:
            return 'Не найдено'
        for article in articles:
            res += '-'*40
            res += f'\n                 Заголовок: {article.get('title', 'Отсутствует')}\n \
            Описание: {article.get('description', 'Отсутствует')}\n \
            Дата: {article.get('publishedAt', 'Отсутствует')[:10]}\n \
            Источник: {article.get('source', {}).get('name')}\n \
            Сcылка: {article.get('url', 'Отсутствует')}\n'
        return res
    except requests.ConnectionError:
        return 'Ошибка подключения к интернету'


print(get_news())

