import aiohttp
import logging
from typing import Optional, Dict
import config

logger = logging.getLogger(__name__)


class WeatherService:
    def __init__(self, api_key: str, api_url: str):
        self.api_key = api_key
        self.api_url = api_url

    async def get_weather(self, city: str) -> Optional[Dict]:
        """Get weather data for a city"""
        try:
            url = f"{self.api_url}?q={city}&appid={self.api_key}&units=metric"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    if response.status == 200:
                        data = await response.json()
                        logger.info(f"Weather data retrieved for {city}")
                        return self._format_weather_data(data)
                    elif response.status == 404:
                        logger.warning(f"City {city} not found")
                        return None
                    else:
                        logger.error(f"API error: {response.status}")
                        return None
        except Exception as e:
            logger.error(f"Error fetching weather: {e}")
            return None

    def _format_weather_data(self, data: Dict) -> Dict:
        """Format weather data for display"""
        return {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": round(data["main"]["temp"]),
            "feels_like": round(data["main"]["feels_like"]),
            "description": data["weather"][0]["description"].title(),
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "wind_speed": data.get("wind", {}).get("speed", 0),
            "wind_deg": data.get("wind", {}).get("deg", 0),
            "visibility": data.get("visibility", 0) / 1000 if data.get("visibility") else None,
        }

    def format_weather_message(self, weather_data: Dict) -> str:
        """Format weather data into a readable message"""
        message = f"🌤️ Weather in {weather_data['city']}, {weather_data['country']}\n\n"
        message += f"🌡️ Temperature: {weather_data['temperature']}°C\n"
        message += f"💭 Feels like: {weather_data['feels_like']}°C\n"
        message += f"☁️ Condition: {weather_data['description']}\n"
        message += f"💧 Humidity: {weather_data['humidity']}%\n"
        message += f"📊 Pressure: {weather_data['pressure']} hPa\n"
        
        if weather_data['wind_speed'] > 0:
            wind_direction = self._get_wind_direction(weather_data['wind_deg'])
            message += f"💨 Wind: {weather_data['wind_speed']} m/s {wind_direction}\n"
        
        if weather_data['visibility']:
            message += f"👁️ Visibility: {weather_data['visibility']} km\n"
        
        return message

    def _get_wind_direction(self, degrees: float) -> str:
        """Convert wind degrees to direction"""
        directions = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
                     "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
        index = int((degrees + 11.25) / 22.5) % 16
        return directions[index]

