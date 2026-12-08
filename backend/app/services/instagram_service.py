
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

INSTAGRAM_USER_ID = os.getenv("INSTAGRAM_USER_ID")
INSTAGRAM_ACCESS_TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN")
GRAPH_API_VERSION = os.getenv("GRAPH_API_VERSION", "v27.0")


async def send_instagram_message(
    recipient_id: str,
    message_text: str
):
    url = (
        f"https://graph.facebook.com/"
        f"{GRAPH_API_VERSION}/{INSTAGRAM_USER_ID}/messages"
    )

    headers = {
        "Authorization": f"Bearer {INSTAGRAM_ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": message_text}
    }

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            url,
            headers=headers,
            json=payload
        )

        if response.is_error:
            print("Instagram send error:", response.text)
            response.raise_for_status()

        return response.json()
