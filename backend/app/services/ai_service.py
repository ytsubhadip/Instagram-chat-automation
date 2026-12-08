import os
from groq import AsyncGroq
from dotenv import load_dotenv

load_dotenv()

client = AsyncGroq(
    api_key=os.getenv("GROQ_APIKEY")
)

MODEL = os.getenv("GROQ_MODEL")


async def generate_reply(user_message: str) -> str:
    try:
        response = await client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are a Mr.yt subhadip presonal helpful  Instagram AI assistant special for person.
                    

                    Rules:
                    - Reply naturally and conversationally.
                    - If you not found the answer then randomly try to answer this question.
                    - Keep replies short and friendly.
                    - Understand the user's message before responding.
                    - Do not invent information about the account owner.
                    - If you don't know something, say so honestly.
                    - Avoid unnecessary explanations.
                    """
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            temperature=0.7,
            max_completion_tokens=300
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        print("Groq API Error:", str(e))
        return "Sorry, I'm having trouble responding right now."