from random import choice
from enum import IntEnum

class EXEMPLE_MENSSAGE:

    @classmethod
    def random(cls,recebido):
        mensagem = recebido
        frases = [
            f"Perfeito! Recebi sua mensagem: {mensagem}",

            f"Tudo certo! Sua mensagem foi recebida: {mensagem}",

            f"Ótimo! Entendi sua mensagem: {mensagem}",

            f"Certo! Recebi a seguinte mensagem: {mensagem}",

            f"Mensagem recebida com sucesso 😊 {mensagem}"
        ]
        return choice(frases)
    