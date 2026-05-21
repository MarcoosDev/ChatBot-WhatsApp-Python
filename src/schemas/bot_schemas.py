from pydantic import BaseModel
from src.config import Waha
from typing import List, Dict, Any

class BotModelMensageSchema(BaseModel):
    session: str
    chatId: str
    text: str

class BotSendMensageSchema(BaseModel):
    url: str
    payload: BotModelMensageSchema
    headers: Dict[str, str] = Waha.headers