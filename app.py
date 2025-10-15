import requests

API_KEY='7ffdaad883f8c137ee21c7bb6b668dd0'

city_name = input("Enter a city name: ")

weather_data = requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units=metric")
if weather_data.status_code ==404:
    print("City Not Found")
else:
    data = weather_data.json()
    weather = data['weather'][0]['main']
    temperature= data['main']['temp']
    feels_like = data["main"]["feels_like"]
    
    print(f"The weather in {city_name} is {weather}")
    print(f"The temperature in {city_name} is {round(temperature)}°C")
    print(f"The temperature in {city_name} feels like {round(feels_like)}°C")

