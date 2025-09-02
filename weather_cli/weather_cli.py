import requests

API_URL = "https://wttr.in/{}?format=j1"

def get_weather(city):
    response = requests.get(API_URL.format(city))
    response.raise_for_status()
    data = response.json()
    current = data["current_condition"][0]
    return {
        "temp_C": current["temp_C"],
        "weather": current["weatherDesc"][0]["value"]
    }

def main():
    city = input("Введите город: ")
    weather = get_weather(city)
    print(f"Температура: {weather['temp_C']}°C")
    print(f"Погода: {weather['weather']}")

if __name__ == "__main__":
    main()