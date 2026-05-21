from src.bot.bot_action import BotActions, User

class BotManegement:
    def __init__(self, user_schema: User.UserSchema):
        self.user_schema = user_schema
        self.send_mensage = BotActions.SendMensage(user_schema = self.user_schema)



