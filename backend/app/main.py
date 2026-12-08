from fastapi import FastAPI
from app.routes.webhook import router

app = FastAPI(
    title="Instagram AI Assistant",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
async def home():
    return {
        "message": "Instagram AI Assistant is running!"
    }