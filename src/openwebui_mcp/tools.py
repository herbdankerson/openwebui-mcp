from typing import Any, Dict, Optional

from pathlib import Path
from typing import Any, Dict, Optional

import httpx
from fastmcp import FastMCP

from .config import settings

# Expose required search/fetch tools plus a stateless Codex chat tool.
mcp = FastMCP(
    name="OpenWebUI MCP",
    instructions="Search/fetch files under /botstuff and call Codex wrapper statelessly.",
)

BASE_PATH = Path("/botstuff").resolve()


def _safe_path(candidate: str | Path) -> Path:
    p = Path(candidate)
    if not p.is_absolute():
        p = BASE_PATH / p
    p = p.resolve()
    if BASE_PATH not in p.parents and p != BASE_PATH:
        raise ValueError("Path is outside /botstuff")
    return p


@mcp.tool()
async def search(query: str, max_results: int = 50, include_preview: bool = True) -> Dict[str, Any]:
    """
    Search files under /botstuff by name/path substring. Returns ids (paths) and optional previews.
    """
    q = (query or "").strip().lower()
    if not q:
        return {"results": []}

    results: list[dict[str, Any]] = []
    for path in BASE_PATH.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(BASE_PATH)
        hay = str(rel).lower()
        if q not in hay:
            continue

        item: dict[str, Any] = {"id": str(path), "path": str(rel)}
        if include_preview:
            try:
                item["preview"] = path.read_text(errors="ignore")[:4000]
            except Exception:
                item["preview"] = None
        results.append(item)
        if len(results) >= max_results:
            break
    return {"results": results}


@mcp.tool()
async def fetch(id: str) -> Dict[str, Any]:
    """
    Fetch file content by id (path). Accepts absolute or relative-to-/botstuff paths.
    """
    path = _safe_path(id)
    if not path.exists() or not path.is_file():
        raise ValueError("File not found")
    content = path.read_text(errors="ignore")
    return {
        "id": str(path),
        "path": str(path.relative_to(BASE_PATH)),
        "content": content,
    }


@mcp.tool()
async def stateless_chat(
    content: str,
    model: Optional[str] = None,
    system: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Stateless chat via Codex wrapper /v1/chat/completions. Does not create or store OWUI chats.

    Example: stateless_chat("Say hi", "gpt-5.1-codex-mini")
    Default model: gpt-5.1-codex-mini. Override with `model` from the available list.
    """
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": content})

    payload = {
        "model": model or settings.default_model,
        "messages": messages,
        "stream": False,
    }

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{settings.codex_base_url}/chat/completions".rstrip("/"),
            json=payload,
        )
        resp.raise_for_status()
        data = resp.json()

    reply = (
        data.get("choices", [{}])[0]
        .get("message", {})
        .get("content", "")
    )
    return {
        "assistant": reply,
        "raw": data,
    }
