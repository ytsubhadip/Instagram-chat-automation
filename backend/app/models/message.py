from datetime import datetime, timezone
from pydantic import BaseModel


class Message(BaseModel):
    sender_id: str
    message_text: str
    sender_type: str
    timestamp: datetime = datetime.now(timezone.utc)