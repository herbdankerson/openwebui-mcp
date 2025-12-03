# OpenWebUI MCP Server

FastMCP wrapper over OpenWebUI's REST API so external MCP clients (e.g., ChatGPT with remote MCP) can drive chats.

## Tools
- `search(query, page=1, limit=60)` – required MCP tool; returns chat ids/titles matching the query.
- `fetch(id)` – required MCP tool; returns the full chat (messages/meta) for a given id.
- `list_chats(page=1)` – list chat titles/ids.
- `get_chat(chat_id)` – fetch a chat with messages.
- `create_chat(title="New Chat")` – create and return a chat id.
- `send_chat_message(content, chat_id=None, model=None, system=None)` – send a message via `/api/v1/chat/completions`; creates a chat if none is provided.

## Config (env)
- `OWUI_BASE_URL` (default `http://openwebui:8080`)
- `OWUI_API_KEY` (required)
- `OWUI_DEFAULT_MODEL` (optional, default `gpt-5.1-codex-mini`)
- `OWUI_REQUEST_TIMEOUT` (optional, seconds)

## Run
```
uvicorn openwebui_mcp.server:app --host 0.0.0.0 --port 8000
```
