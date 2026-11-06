"""HTTP entry for kika-obsidian — same server, streamable-http transport.

Run:  .venv/bin/python server_http.py     → http://127.0.0.1:8744/mcp
Added 2026-07-28 so WeeklyContentCalendar's in-app MCP client can connect.
server.py stays untouched (stdio for Claude Code as before).
"""
from server import mcp

if __name__ == "__main__":
    mcp.settings.host = "127.0.0.1"
    mcp.settings.port = 8744
    mcp.run(transport="streamable-http")
