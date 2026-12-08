import asyncio
from app.services.ai_service import generate_reply


async def main():
    reply = await generate_reply(
        "Hi! Can you tell me about your services?"
    )

    print("AI Reply:", reply)


if __name__ == "__main__":
    asyncio.run(main())