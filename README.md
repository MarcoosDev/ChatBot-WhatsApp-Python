# Bot Universal 🤖

Um bot WhatsApp baseado em FastAPI que integra com WAHA (WhatsApp HTTP API) para automatizar conversas e gerenciar fluxos de interação com usuários.

## 🎯 Características

- **API FastAPI** em tempo real para recebimento de mensagens
- **Integração WAHA** para envio/recebimento via WhatsApp
- **Schemas Pydantic** para validação de dados
- **Fluxo de Conversa** com rastreamento de estágios
- **Templates de Mensagens** com respostas customizáveis
- **Gerenciamento de Usuários** com chat ID e sessão

## 📋 Estrutura do Projeto

```
bot_universal/
├── src/
│   ├── main.py                 # Aplicação FastAPI principal
│   ├── config/
│   │   └── __init__.py        # Configurações WAHA (variáveis de ambiente)
│   ├── bot/
│   │   ├── bot_service.py     # Lógica do gerenciamento do bot
│   │   └── bot_action.py      # Ações do bot (envio de mensagens)
│   ├── schemas/
│   │   ├── bot_schemas.py     # Schemas de mensagens do bot
│   │   ├── user_schema.py     # Schemas de usuário e conversa
│   │   └── waha_schema.py     # Schemas de eventos WAHA
│   ├── messages/
│   │   └── agendar_messages.py # Templates de mensagens
│   ├── services/
│   │   └── lid_converter.py   # Conversor de chat ID
│   └── routes/
├── run.py                      # Entry point da aplicação
└── .env                        # Variáveis de ambiente (não commitado)
```

## 🚀 Início Rápido

### Pré-requisitos

- Python 3.8+
- pip ou poetry
- Conta WAHA com API key

### Instalação

1. **Clone o repositório**
```bash
git clone  https://github.com/MarcoosDev/ChatBot-WhatsApp-Python.git
cd bot_universal
```

2. **Crie um ambiente virtual**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Configure as variáveis de ambiente**

Crie um arquivo `.env` na raiz do projeto:

```env
url=https://your-waha-instance.com/api/sendText"
urlLid=https://your-waha-instance.com/api/{session}/lids/{lid}
WAHA_API_KEY=your_api_key_here
```

5. **Execute a aplicação**
```bash
python run.py
```

A API estará disponível em `http://127.0.0.1:8000`

## 📚 Uso

### Documentação Interativa

Acesse a documentação Swagger em:
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

### Endpoint Principal

**POST** `/api/bot`

Recebe eventos de mensagens do WhatsApp via webhook do WAHA.

**Payload de Exemplo:**
```json
{
  "session": "default",
  "payload": {
    "from_": "5511999999999",
    "body": "Olá bot!"
  }
}
```

**Resposta:**
```json
200
```

## 🔧 Como Funciona

1. **Recebimento**: WAHA envia evento para `/api/bot`
2. **Conversão**: Chat ID é convertido via `lid_converter`
3. **Criação de User**: Schema de usuário é criado com chatId, session e texto
4. **Gerenciamento**: `BotManegement` inicializa ações do bot
5. **Envio**: Mensagem é enviada de volta via `BotActions.SendMensage`

### Fluxo de Mensagem

```python
# Recebe mensagem
WhatsAppEvent → converter_lid → User.UserSchema

# Processa
BotManegement → BotActions.SendMensage

# Envia
requests.post(WAHA_API) → Resposta para usuário
```

## 📦 Componentes Principais

### BotManegement
Gerencia o fluxo do bot para um usuário específico.

```python
from src.bot.bot_service import BotManegement

bot = BotManegement(user_schema=user)
bot.send_mensage.for_user("Sua mensagem aqui")
```

### BotActions
Envia mensagens para usuários.

```python
from src.bot.bot_action import BotActions

sender = BotActions.SendMensage(user_schema=user)
sender.for_user("Olá!")  # Com user pré-configurado
sender.for_("Olá!", session="default", chat_id="5511999999999")  # Manual
```

### Schemas

- **UserSchema**: Dados básicos do usuário (chatId, session, text)
- **ConversationBase**: Rastreamento de conversa (stage, last_message, etc)
- **BotModelMensageSchema**: Formato de mensagem para WAHA

## 🎨 Customização

### Adicionar Novas Mensagens

Em `src/messages/agendar_messages.py`:

```python
class EXEMPLE_MENSSAGE:
    @classmethod
    def random(cls, recebido):
        frases = [
            f"Sua resposta: {recebido}",
            # Adicione mais opções...
        ]
        return choice(frases)
```

### Tratamento de Erros

O bot captura erros de requisição e inesperados:

```python
except RequestException as e:
    print(f"erro ao enviar mensagem: {e}")
except Exception as e:
    print(f"erro inesperado: {e}")
```

## ⚙️ Variáveis de Ambiente

| Variável | Descrição |
|----------|-----------|
| `url` | URL do endpoint de envio de mensagens WAHA |
| `urlLid` | URL do endpoint de conversão de chat ID WAHA |
| `WAHA_API_KEY` | Chave de autenticação da API WAHA |

## 🐛 Troubleshooting

### "erro ao enviar mensagem"
- Verifique se as variáveis de ambiente estão corretas
- Confirme que a instância WAHA está ativa
- Valide o formato do chatId

### Mensagem não é recebida
- Verifique se o webhook do WAHA está apontando para `http://seu-dominio/api/bot`
- Confirme que a sessão WhatsApp está ativa no WAHA
- Verifique os logs da aplicação


