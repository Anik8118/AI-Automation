import requests

URL = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 23.8103,
    "longitude": 90.4125,
    "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
    "timezone": "Asia/Dhaka",
}

response = requests.get(URL, params=params, timeout=15)
data = response.json()
current = data["current"]

print("Temperature", current["temperature_2m"], "°C")
print("Humidity", current["relative_humidity_2m"], "%")
print("Wind Speed: ", current["wind_speed_10m"])

if current["temperature_2m"] > 30:
    print("Today is Hot!")
else:
    print("Today is Comfortable!")

print("Status Code: ", response.status_code)
print("Wind Speed", current["wind_speed_10m"], "km/h")