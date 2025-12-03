import logging

from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse

from .client import client
from .tools import mcp

logger = logging.getLogger("openwebui_mcp.server")

# FastMCP exposes a Starlette/FastAPI-like app for HTTP transport.
app = mcp.http_app()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("shutdown")
async def shutdown_event() -> None:
    await client.close()


@app.route("/.well-known/mcp.json")
async def mcp_manifest(request):
    """
    Minimal MCP manifest for ChatGPT/Deep Research.
    """
    return JSONResponse({
        "name": "openwebui-mcp",
        "version": "0.1.0",
        "capabilities": {"experimentalChannel": "sse", "rpcVersions": ["1.0"]},
        "endpoints": {"sse": "/mcp"},
        "instructions": (
            "Tools: search/fetch files under /botstuff. stateless_chat(content, model) sends a "
            "single turn to Codex and returns the reply (no state stored). Default model: "
            "gpt-5.1-codex-mini. Available models: gpt-5.1-codex-max, gpt-5.1-codex, "
            "gpt-5.1, gpt-5.1-codex-mini."
        ),
    })
