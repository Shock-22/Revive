"""
Configuration template for the disaster monitoring API
Copy this file to config.py and update with your credentials
"""
import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent.parent

# Database Configuration
MONGODB_URI = "your_mongodb_connection_string_here"
DATABASE_NAME = "your_database_name"
COLLECTION_NAME = "your_collection_name"

# Groq API Configuration
GROQ_API_KEY = "your_groq_api_key_here"
GROQ_BASE_URL = "https://api.groq.com/openai/v1"
GROQ_MODEL = "llama-3.1-70b-versatile"

# Twitter Configuration
TWITTER_COOKIE_FILE = BASE_DIR / "config" / "twitter_cookies.json"
TWITTER_ACCOUNTS = [
    "https://x.com/Indiametdept",
    "https://x.com/Chennai_Rains",
    "https://x.com/IndiaWeather12",
    "https://x.com/ndmaindia",
    "https://x.com/DDNewsLive",
    "https://x.com/AIRNewsAlerts",
    "https://x.com/MumbaiRains",
    "https://x.com/skymetweather",
    "https://x.com/PTI_News",
    "https://x.com/ANI",
    "https://x.com/ndrf_hq",
    "https://x.com/HMOIndia"
]
MAX_TWEETS_PER_ACCOUNT = 10

# Selenium Configuration
CHROME_DRIVER_PATH = r"C:\Program Files\Driver\chromedriver.exe"  # Update this path
SELENIUM_TIMEOUT = 10

# Data Paths
DATA_DIR = BASE_DIR / "data"
TWEETS_DIR = DATA_DIR / "tweets"
EARTHQUAKE_DIR = DATA_DIR / "earthquake"

# API Configuration
FLASK_DEBUG = True
FLASK_HOST = "127.0.0.1"
FLASK_PORT = 5000

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# External APIs
EARTHQUAKE_API_URL = "https://riseq.seismo.gov.in/riseq/earthquake"
NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
NOMINATIM_HEADERS = {"User-Agent": "DisasterMonitor/1.0"}

# Severity Thresholds
EARTHQUAKE_SEVERITY = {
    "low": 4.0,
    "medium": 6.0,
    "high": float('inf')
}