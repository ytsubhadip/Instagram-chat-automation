
import os
from dotenv import load_dotenv

load_dotenv(override=True)

token = os.getenv("INSTAGRAM_ACCESS_TOKEN")

if not token:
    print("ERROR: Instagram access token not found in .env")
else:
    token = token.strip()

    print("Token found:", True)
    print("Token length:", len(token))
    print("Token preview:", token[:5] + "..." + token[-4:])
    print("Has Bearer prefix:", token.lower().startswith("bearer "))
    print("Contains spaces:", " " in token)
