import os
from dotenv import load_dotenv

load_dotenv()
class Waha:
    send_mensage_url = os.getenv("url")
    converter_lid_url = os.getenv("urlLid")
    api_key = os.getenv("WAHA_API_KEY")
    headers = {
                "X-Api-Key": api_key,
                "Content-Type": "application/json",
            }
    