# Weather App 🌥️

A simple weather app that shows current weather using OpenWeatherMap API.

## Features
- Shows current weather condition
- Displays temperature in Celsius
- Shows "feels like" temperature
- Error handling for invalid city names
- Simple command-line interface

## Technologies Used
- Python 3
- `requests` library
- OpenWeatherMap API

## How to Run
### 1.Prerequisites
- Python 3 installed on your system 
- `pip`

### 2.Installation
Clone or download this repository, then install dependencies:
```
pip install requests
```

### 3.Get API Key
- Go to https://openweathermap.org/api
- Sign up for a free account and get your API key from your account dashboard 

### 4.Configure 
Open `app.py` and replace the API_KEY:
```
API_KEY='your_api_key'
```

### 5.Run
```
python app.py
```

Enter a city name when prompted.

### Example Output
```
The weather in Istanbul is Rain
The temperature in Istanbul is 17°C
The temperature in Istanbul feels like 17°C
```

## License
This project is open source and available for educational purposes.
