import os
from dotenv import load_dotenv

load_dotenv()

META_APP_ID = os.getenv("META_APP_ID")
META_APP_SECRET = os.getenv("META_APP_SECRET")

INSTAGRAM_ACCESS_TOKEN = os.getenv(
    "INSTAGRAM_ACCESS_TOKEN"
)

WEBHOOK_VERIFY_TOKEN = os.getenv(
    "WEBHOOK_VERIFY_TOKEN"
)