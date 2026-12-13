"""
Command-line weather app using the OpenWeather API.
Shows current weather and a 5-day forecast for any city.
The API key is read from a .env file and never stored in the code.
"""

import os
from datetime import datetime

import requests
from dotenv import load_dotenv

load_dotenv()                                   # reads .env into environment
API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5"
TIMEOUT = 10
UNITS = "metric"                                # Celsius, wind in m/s


def get_json(endpoint, city):
    """Call the API. Return parsed JSON, or None with a clear message."""
    params = {"q": city, "appid": API_KEY, "units": UNITS}
    try:
        response = requests.get(f"{BASE_URL}/{endpoint}", params=params, timeout=TIMEOUT)
    except requests.exceptions.RequestException as error:
        print(f"Network problem: {error}")
        return None

    if response.status_code == 200:
        return response.json()
    if response.status_code == 404:
        print(f"City '{city}' not found. Check the spelling.")
    elif response.status_code == 401:
        print("Invalid API key. Check your .env file "
              "(new keys can take up to a couple of hours to activate).")
    elif response.status_code == 429:
        print("Too many requests. Wait a little and try again.")
    else:
        print(f"Unexpected error: HTTP {response.status_code}")
    return None


def show_current(data):
    """Print the useful fields of the current-weather response."""
    name = data.get("name", "Unknown")
    country = data.get("sys", {}).get("country", "")
    temp = data.get("main", {}).get("temp", "N/A")
    humidity = data.get("main", {}).get("humidity", "N/A")
    weather_list = data.get("weather") or [{}]
    description = weather_list[0].get("description", "N/A")
    wind = data.get("wind", {}).get("speed", "N/A")

    print(f"\nCurrent weather in {name}, {country}")
    print("-" * 40)
    print(f"Temperature : {temp} °C")
    print(f"Humidity    : {humidity} %")
    print(f"Conditions  : {description.capitalize()}")
    print(f"Wind speed  : {wind} m/s")


def pick_daily(forecast):
    """From 3-hourly entries pick one per day (closest to 12:00)."""
    best = {}
    for item in forecast.get("list", []):
        stamp = item.get("dt_txt")
        if not stamp:
            continue
        date, time_part = stamp.split(" ")
        hour = int(time_part[:2])
        gap = abs(hour - 12)
        if date not in best or gap < best[date][0]:
            best[date] = (gap, item)
    return [best[d][1] for d in sorted(best)][:5]


def show_forecast(forecast):
    """Print a small table: date, temperature, description."""
    days = pick_daily(forecast)
    if not days:
        print("No forecast data available.")
        return

    print("\n5-day forecast")
    print(f"{'Date':<14}{'Temp (°C)':<12}Description")
    print("-" * 44)
    for item in days:
        date = datetime.strptime(item["dt_txt"][:10], "%Y-%m-%d").strftime("%a %d %b")
        temp = item.get("main", {}).get("temp", "N/A")
        desc = (item.get("weather") or [{}])[0].get("description", "N/A")
        print(f"{date:<14}{temp:<12}{desc.capitalize()}")


def main():
    if not API_KEY:
        print("API key missing. Create a .env file with:\n"
              "OPENWEATHER_API_KEY=your_key_here")
        return

    print("Weather App (press Enter on an empty line to exit)")
    while True:
        city = input("\nEnter city name: ").strip()
        if not city:
            print("Goodbye!")
            break

        current = get_json("weather", city)
        if current is None:
            continue
        show_current(current)

        forecast = get_json("forecast", city)
        if forecast is not None:
            show_forecast(forecast)


if __name__ == "__main__":
    main()
