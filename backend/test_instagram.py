import os
import httpx
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
user_id = os.getenv("INSTAGRAM_USER_ID")
version = os.getenv("GRAPH_API_VERSION", "v27.0")

url = f"https://graph.facebook.com/{version}/{user_id}"

response = httpx.get(
    url,
    params={
        "fields": "id,username",
        "access_token": token
    }
)

print("Status:", response.status_code)
print("Response:", response.json())