
from fastapi import APIRouter, Request, Query, HTTPException
from fastapi.responses import PlainTextResponse

from app.config import WEBHOOK_VERIFY_TOKEN
from app.services.ai_service import generate_reply
from app.services.instagram_service import send_instagram_message

router = APIRouter()


# Meta webhook verification
@router.get("/webhook")
async def verify_webhook(
    mode: str = Query(None, alias="hub.mode"),
    token: str = Query(None, alias="hub.verify_token"),
    challenge: str = Query(None, alias="hub.challenge")
):
    if mode == "subscribe" and token == WEBHOOK_VERIFY_TOKEN:
        return PlainTextResponse(challenge or "")

    raise HTTPException(status_code=403, detail="Verification failed")


# Receive Instagram messages
@router.post("/webhook")
async def receive_message(request: Request):

    try:
        data = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    print("\n========== WEBHOOK RECEIVED ==========")
    print("Payload:", data)

    if data.get("object") != "instagram":
        print("Not an Instagram event")
        return {"status": "ignored"}

    for entry in data.get("entry", []):

        for event in entry.get("messaging", []):

            message = event.get("message", {})

            # Ignore our own messages
            if message.get("is_echo"):
                continue

            sender_id = event.get("sender", {}).get("id")
            message_text = message.get("text")

            if not sender_id or not message_text:
                print("No text message found")
                continue

            print("Incoming DM:", message_text)

            try:
                # Generate AI response
                print("Generating Groq response...")

                ai_reply = await generate_reply(message_text)

                print("Groq reply:", ai_reply)

                # Send response to Instagram
                result = await send_instagram_message(
                    recipient_id=sender_id,
                    message_text=ai_reply
                )

                print("Instagram response:", result)

            except Exception as e:
                print("Message processing error:", str(e))

    return {"status": "EVENT_RECEIVED"}
