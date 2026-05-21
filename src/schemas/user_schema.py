from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class User:
    class UserSchema(BaseModel):
        chatId : str
        session : str
        text : str


    class ConversationBase(BaseModel):
        number: Optional[str] = None
        last_message: Optional[str] = None
        current_stage: Optional[str] = "start"
        last_stage: Optional[str] = None
        alert_delay: Optional[bool] = False


    class ConversationCreate(ConversationBase):
        pass


    class ConversationUpdate(BaseModel):
        number: Optional[str] = None
        last_message: Optional[str] = None
        current_stage: Optional[str] = None
        last_stage: Optional[str] = None
        alert_delay: Optional[bool] = None


    class ConversationResponse(ConversationBase):
        id: Optional[int] = None
        last_message_time: Optional[datetime] = None

        model_config = ConfigDict(from_attributes=True)
