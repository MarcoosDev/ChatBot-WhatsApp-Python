import requests
from src.schemas.user_schema import User
from src.schemas.bot_schemas import BotSendMensageSchema, BotModelMensageSchema
from src.config import Waha
from requests.exceptions import RequestException

class BotActions:

    class SendMensage:
        def __init__(self, user_schema : User.UserSchema = None):
            self.user_schema = user_schema

        def for_user(self, text : str)-> dict:
            try:
                user_schema = self.user_schema

                modelo_de_mensagem = BotModelMensageSchema(
                    session = user_schema.session,
                    chatId = user_schema.chatId,
                    text = text
                )

                return requests.post(
                    url= Waha.send_mensage_url,
                    json= modelo_de_mensagem.model_dump(),
                    headers=Waha.headers
                )
            
            except RequestException as e:
                print(f"erro ao enviar mensagem: {e}")

            except Exception as e:
                print(f"erro inesperado: {e}")
        
        def for_(self, text : str, session : str, chat_id : str)-> dict:
            try:
                modelo_de_mensagem = BotModelMensageSchema(
                    session = session,
                    chatId = chat_id,
                    text = text
                )

                return requests.post(
                    url= Waha.send_mensage_url,
                    json= modelo_de_mensagem.model_dump(),
                    headers=Waha.headers
                )

            except RequestException as e:
                print(f"erro ao enviar mensagem: {e}")

            except Exception as e:
                print(f"erro inesperado: {e}")