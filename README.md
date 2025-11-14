# Weather Bot - Telegram Bot with Django Admin Panel

A professional Telegram bot built with Python, aiogram 3, and Django admin panel. This bot provides weather information for any city worldwide using the OpenWeatherMap API, with full request history tracking and an administrative interface.

## 🌟 Features

- **Weather Information**: Get real-time weather data for any city
- **Request History**: All user requests are logged and stored in the database
- **User Management**: Track all bot users and their activity
- **Django Admin Panel**: Full-featured admin interface for managing users and viewing statistics
- **Logging**: Comprehensive logging system for debugging and monitoring
- **Database Integration**: SQLite database for data persistence

## 🛠️ Technologies

- **Python 3.8+**
- **aiogram 3.13.1** - Modern Telegram Bot framework
- **Django 5.0.6** - Admin panel framework
- **SQLite** - Database (can be switched to PostgreSQL)
- **OpenWeatherMap API** - Weather data provider
- **aiohttp** - Async HTTP client

## 📋 Prerequisites

- Python 3.8 or higher
- Telegram Bot Token (get it from [@BotFather](https://t.me/BotFather))
- OpenWeatherMap API Key (get it from [OpenWeatherMap](https://openweathermap.org/api))

## 🚀 Installation

1. **Clone the repository** (or navigate to the project directory)

2. **Create a virtual environment**:
```bash
python -m venv venv
```

3. **Activate the virtual environment**:
   - On Windows:
   ```bash
   venv\Scripts\activate
   ```
   - On Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**:
```bash
pip install -r requirements.txt
```

5. **Configure environment variables**:
   - Copy `ENV_EXAMPLE.txt` to `.env` (or create `.env` file manually)
   - Fill in your credentials:
   ```
   BOT_TOKEN=your_telegram_bot_token
   WEATHER_API_KEY=your_openweathermap_api_key
   SECRET_KEY=your-django-secret-key
   ```

## 🎯 Usage

### Running the Telegram Bot

Start the bot with:
```bash
python -m bot.main
```

The bot will start polling for messages. You can interact with it on Telegram.

### Bot Commands

- `/start` - Start the bot and see welcome message
- `/weather <city>` - Get weather for a specific city
- `/history` - View your request history
- `/help` - Show help message

You can also just type a city name directly, and the bot will fetch the weather!

### Running Django Admin Panel

1. **Run migrations**:
```bash
python manage.py migrate
```

2. **Create a superuser**:
```bash
python manage.py createsuperuser
```

3. **Sync bot database with Django** (optional, if you have existing data):
```bash
python manage.py sync_db
```

4. **Start the development server**:
```bash
python manage.py runserver
```

5. **Access the admin panel**:
   - Open your browser and go to: `http://127.0.0.1:8000/admin/`
   - Login with your superuser credentials

## 📁 Project Structure

```
weather-bot/
├── bot/                    # Telegram bot application
│   ├── __init__.py
│   ├── main.py            # Bot entry point
│   ├── handlers.py        # Message handlers
│   ├── weather_service.py # Weather API integration
│   └── database.py        # Database operations
├── django_admin/          # Django project
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── admin_panel/           # Django app for admin
│   ├── models.py          # Database models
│   ├── admin.py           # Admin panel configuration
│   └── management/
│       └── commands/
│           └── sync_db.py # Database sync command
├── config.py              # Configuration loader
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

## 🗄️ Database Models

### TelegramUser
- Stores information about bot users
- Fields: telegram_id, username, first_name, last_name, timestamps

### RequestHistory
- Stores all user requests and responses
- Fields: user, command, city, response, timestamps

## 🔧 Configuration

All configuration is done through environment variables in the `.env` file:

- `BOT_TOKEN` - Your Telegram bot token
- `WEATHER_API_KEY` - OpenWeatherMap API key
- `WEATHER_API_URL` - Weather API endpoint (default: OpenWeatherMap)
- `DATABASE_URL` - Database connection string
- `SECRET_KEY` - Django secret key
- `DEBUG` - Django debug mode
- `ALLOWED_HOSTS` - Allowed hosts for Django

## 📊 Admin Panel Features

The Django admin panel provides:

- **User Management**: View all bot users, their activity, and statistics
- **Request History**: Browse all weather requests with filters and search
- **Statistics**: View total users, requests, and daily activity
- **Data Export**: Export data in various formats

## 🐛 Logging

The bot logs all activities to:
- Console output
- `bot.log` file

Log levels: INFO, WARNING, ERROR, DEBUG

## 🔒 Security Notes

- Never commit your `.env` file to version control
- Use strong `SECRET_KEY` for Django in production
- Set `DEBUG=False` in production
- Use environment variables for all sensitive data

## 📝 License

This project is created for portfolio purposes.

## 👨‍💻 Author

Created as a portfolio project demonstrating:
- Python backend development
- Telegram bot development with aiogram
- API integration
- Database management
- Django admin panel
- Logging and error handling

## 🤝 Contributing

This is a portfolio project, but suggestions and improvements are welcome!

## 📞 Support

For issues or questions, please open an issue in the repository.

---

**Note**: This bot requires an active internet connection and valid API keys to function properly.

