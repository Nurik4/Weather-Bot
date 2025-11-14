from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import logging

import config
from bot.weather_service import WeatherService
from bot.database import Database

logger = logging.getLogger(__name__)

router = Router()
db = Database()
weather_service = WeatherService(
    api_key=config.WEATHER_API_KEY,
    api_url=config.WEATHER_API_URL
)


class WeatherStates(StatesGroup):
    waiting_for_city = State()


@router.message(CommandStart())
async def cmd_start(message: Message):
    """Handle /start command"""
    user = message.from_user
    
    # Save user to database
    db.add_user(
        telegram_id=user.id,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name
    )
    
    welcome_message = (
        "🌤️ Welcome to Weather Bot!\n\n"
        "I can help you get weather information for any city.\n\n"
        "Available commands:\n"
        "/weather <city> - Get weather for a city\n"
        "/history - View your request history\n"
        "/help - Show this help message\n\n"
        "Just send me a city name or use /weather command!"
    )
    
    await message.answer(welcome_message)
    
    # Log the command
    db.save_request(
        user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        command="/start",
        response="Welcome message sent"
    )


@router.message(Command("help"))
async def cmd_help(message: Message):
    """Handle /help command"""
    help_message = (
        "🌤️ Weather Bot Commands:\n\n"
        "/weather <city> - Get weather information for a city\n"
        "Example: /weather London\n\n"
        "/history - View your last 10 weather requests\n\n"
        "/help - Show this help message\n\n"
        "You can also just type a city name and I'll get the weather for you!"
    )
    
    await message.answer(help_message)
    
    user = message.from_user
    db.save_request(
        user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        command="/help",
        response="Help message sent"
    )


@router.message(Command("weather"))
async def cmd_weather(message: Message, state: FSMContext):
    """Handle /weather command"""
    user = message.from_user
    command_args = message.text.split(maxsplit=1)
    
    if len(command_args) > 1:
        city = command_args[1]
        await process_weather_request(message, city, user)
    else:
        await message.answer("Please provide a city name.\nExample: /weather London")
        await state.set_state(WeatherStates.waiting_for_city)


@router.message(WeatherStates.waiting_for_city)
async def process_city_input(message: Message, state: FSMContext):
    """Process city name from user input"""
    city = message.text
    user = message.from_user
    await state.clear()
    await process_weather_request(message, city, user)


@router.message(F.text)
async def handle_text_message(message: Message):
    """Handle plain text messages (treat as city names)"""
    city = message.text.strip()
    user = message.from_user
    
    # Save user
    db.add_user(
        telegram_id=user.id,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name
    )
    
    await process_weather_request(message, city, user)


async def process_weather_request(message: Message, city: str, user):
    """Process weather request for a city"""
    await message.answer("🔍 Searching for weather information...")
    
    weather_data = await weather_service.get_weather(city)
    
    if weather_data:
        weather_message = weather_service.format_weather_message(weather_data)
        await message.answer(weather_message)
        
        # Save to history
        db.save_request(
            user_id=user.id,
            username=user.username,
            first_name=user.first_name,
            command="weather",
            city=city,
            response="Weather data retrieved successfully"
        )
    else:
        error_message = (
            f"❌ Sorry, I couldn't find weather information for '{city}'.\n\n"
            "Please check the city name and try again.\n"
            "Example: London, New York, Moscow"
        )
        await message.answer(error_message)
        
        # Save error to history
        db.save_request(
            user_id=user.id,
            username=user.username,
            first_name=user.first_name,
            command="weather",
            city=city,
            response="City not found"
        )


@router.message(Command("history"))
async def cmd_history(message: Message):
    """Handle /history command"""
    user = message.from_user
    history = db.get_user_history(user.id, limit=10)
    
    if not history:
        await message.answer("📝 You don't have any request history yet.")
        return
    
    history_message = "📝 Your Recent Requests:\n\n"
    
    for i, record in enumerate(history[:10], 1):
        city = record.get("city", "N/A")
        created_at = record.get("created_at", "")
        status = "✅" if record.get("response") == "Weather data retrieved successfully" else "❌"
        
        history_message += f"{i}. {status} {city} - {created_at}\n"
    
    await message.answer(history_message)
    
    db.save_request(
        user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        command="/history",
        response=f"History displayed ({len(history)} records)"
    )

