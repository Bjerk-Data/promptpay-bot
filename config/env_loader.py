# config/env_loader.py

import os
from dotenv import load_dotenv

REQUIRED_VARS = [
    "BOT_TOKEN",
    "DB_URL",
    "STRIPE_SECRET"
]

def load_env():
    # Load .env into environment variables
    load_dotenv()

    # Validate required variables
    missing = [var for var in REQUIRED_VARS if var not in os.environ]
    if missing:
        raise EnvironmentError(f"Missing required environment variables: {', '.join(missing)}")

    # Return env values as dictionary
    return {
        "BOT_TOKEN": os.getenv("BOT_TOKEN"),
        "DB_URL": os.getenv("DB_URL"),
        "STRIPE_SECRET": os.getenv("STRIPE_SECRET"),
        "DEFAULT_LANG": os.getenv("DEFAULT_LANG", "en")  # fallback if not present
    }
