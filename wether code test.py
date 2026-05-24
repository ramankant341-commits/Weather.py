import requests
import time
import os

API_KEY = "abcd1234xyz567891"   # 👈 put your correct API key


# 🌍 Auto Detect Location
def get_current_city():
    try:
        res = requests.get("http://ip-api.com/json/", timeout=5)
        data = res.json()
        return data.get("city")
    except:
        return None


# 🧹 Clear Screen (for live effect)
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


# 🌤 Get Weather
def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        if response.status_code != 200:
            print(f"❌ Error: {data.get('message')}")
            return False

        clear_screen()

        print("=" * 45)
        print("🌍 LIVE WEATHER REPORT")
        print("=" * 45)

        print(f"📍 Location   : {data['name']}, {data['sys']['country']}")
        print(f"🌡 Temperature: {data['main']['temp']} °C")
        print(f"🤒 Feels Like : {data['main']['feels_like']} °C")
        print(f"💧 Humidity   : {data['main']['humidity']}%")
        print(f"🌬 Wind Speed : {data['wind']['speed']} m/s")
        print(f"🌥 Condition  : {data['weather'][0]['description'].title()}")

        print("=" * 45)
        print("🔄 Auto अपडेट हर 10 सेकंड में... (Ctrl+C to stop)")

        return True

    except requests.exceptions.RequestException as e:
        print("❌ Network Error:", e)
        return False


# 🚀 Main App
def main():
    print("🌦 Real-Time Weather App")

    while True:
        print("\n1. Enter City")
        print("2. Auto Detect Location")
        print("3. Exit")

        choice = input("Choose (1/2/3): ").strip()

        if choice == "1":
            city = input("Enter city name: ").strip()

        elif choice == "2":
            city = get_current_city()
            if not city:
                print("❌ Location detection failed")
                continue
            print(f"📍 Detected Location: {city}")

        elif choice == "3":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice")
            continue

        # 🔁 Live Loop
        try:
            while True:
                success = get_weather(city)
                if not success:
                    break
                time.sleep(10)   # refresh every 10 sec
        except KeyboardInterrupt:
            print("\n⏹ Stopped live updates")


if __name__ == "__main__":
    main()