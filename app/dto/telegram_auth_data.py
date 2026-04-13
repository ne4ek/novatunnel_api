from typing import Optional
from pydantic import BaseModel

class TelegramAuthData(BaseModel):
    id: int  # Changed to int
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    auth_date: float  # Changed to float for timestamp
    uuid: str