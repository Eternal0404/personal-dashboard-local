from fastapi import APIRouter
import requests

router = APIRouter()

API_KEY = None  # Optional: Set your OpenWeatherMap API key here

@router.get("/{city}")
def get_weather(city: str):
    if not API_KEY:
        return {"message": "Weather unavailable (Offline mode)"}
    try:
        response = requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}")
        if response.status_code == 200:
            data = response.json()
            return {
                "city": data["name"],
                "temp": data["main"]["temp"] - 273.15,  # Convert to Celsius
                "description": data["weather"][0]["description"]
            }
        else:
            return {"message": "Weather unavailable (Offline mode)"}
    except:
        return {"message": "Weather unavailable (Offline mode)"}