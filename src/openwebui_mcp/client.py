import httpx
from typing import Any, Dict, Optional

from .config import settings


class OpenWebUIClient:
    """Thin HTTP client for OpenWebUI REST APIs."""

    def __init__(self) -> None:
        self._client = httpx.AsyncClient(
            base_url=settings.owui_base_url.rstrip("/"),
            headers={"Authorization": f"Bearer {settings.owui_api_key}"},
        )

    async def close(self) -> None:
        await self._client.aclose()

    async def get(self, path: str, params: Optional[Dict[str, Any]] = None) -> Any:
        resp = await self._client.get(path, params=params)
        resp.raise_for_status()
        return resp.json()

    async def post(self, path: str, json: Dict[str, Any]) -> Any:
        resp = await self._client.post(path, json=json)
        resp.raise_for_status()
        return resp.json()


client = OpenWebUIClient()
