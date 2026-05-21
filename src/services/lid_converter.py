import requests
from requests.exceptions import RequestException
from src.config import Waha

async def converter_lid(lid: str, session: str) -> str:
    try:
        response = requests.get(
            url=Waha.converter_lid_url.format(
                session=session,
                lid=lid
            ),
            headers=Waha.headers,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()
        return data.get("pn", lid)

    except RequestException as e:
        print(f"erro ao converter lid: {e}")
        return lid

    except Exception as e:
        print(f"erro inesperado: {e}")
        return lid