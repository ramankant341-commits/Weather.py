import requests

api_key = "d81f192a6d5bd7f710a9da4c76434739"
city = input("Enter city name: ")

# Country code (,IN) hata diya hai taaki search broad rahe
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

try:
    response = requests.get(url)
    data = response.json()

    if data["cod"] == 200:
        city_name = data["name"]
        
        # Temperature hamesha Kelvin mein aata hai agar 'units' kaam na kare
        # Isliye hum hamesha Celsius mein convert karenge
        kelvin_temp = data["main"]["temp"]
        celsius_temp = round(kelvin_temp - 273.15, 2)

        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]

        print(f"\n Weather in {city_name}")
        print("----------------------")
        print(f"Temperature: {celsius_temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {weather.capitalize()}")
    else:
        # Ye line batayegi ki API ko dikkat kya hai
        print(f" Error: {data.get('message')}")

except Exception as e:
    print(f" Python Error: {e}")