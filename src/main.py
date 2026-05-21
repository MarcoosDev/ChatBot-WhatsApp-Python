from fastapi import FastAPI, APIRouter, Depends
from datetime import time
from src.bot.bot_service import BotManegement
from src.schemas import WhatsAppEvent, User
from src.services.lid_converter import converter_lid
from src.messages import EXEMPLE_MENSSAGE


app = FastAPI(
    title="Bot modelo base",
    version="0.0.1"
)

bot = APIRouter(
    tags=["Conexão WAHA"],  
    prefix="/api"
)

@bot.post("/bot")
async def bot_mensage(evento : WhatsAppEvent):

    user = User.UserSchema(
        chatId = await converter_lid(evento.payload.from_, evento.session),
        session = evento.session,
        text = evento.payload.body
    )

    bot = BotManegement(
        user_schema = user,
    )
    
    bot.send_mensage.for_user(EXEMPLE_MENSSAGE.random(
        recebido = user.text 
    ))

    return 200

app.include_router(bot)    