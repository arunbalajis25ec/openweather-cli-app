# Weather CLI

A command-line weather app that shows the current weather and a 5-day
forecast for any city, using the [OpenWeather API](https://openweathermap.org/api).

## Features
- Current temperature, humidity, conditions and wind speed
- 5-day forecast table (one entry per day)
- Error handling: city not found (404), bad key (401), network problems
- API key stored in `.env`, never in the code or the repository

## Setup
1. Create a free account at https://openweathermap.org and copy your API key
   (a new key can take up to a couple of hours to activate).
2. Install dependencies:
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```
3. Create a `.env` file (copy `.env.example`) and add your key:
```
OPENWEATHER_API_KEY=your_key_here
```
4. Run:
```bash
python weather.py
```

## Usage
Type a city name (for example `London` or `Chennai`). Press Enter on an empty
line to quit.

## Security
- `.env` is listed in `.gitignore`.
- Run `git status` before committing and confirm `.env` is not listed.

## Tech
Python 3, requests, python-dotenv, OpenWeather API
