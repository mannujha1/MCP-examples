"""Lesson 6 client: call the HTTP server from a separate process.

Start `server.py` first. A URL tells the SDK to use Streamable HTTP; entering
the client context opens the connection and negotiates MCP capabilities.
"""

import anyio
from mcp import Client


async def main() -> None:
    """Connect to the local HTTP endpoint and call its square tool."""
    async with Client("http://127.0.0.1:8000/mcp") as client:
        result = await client.call_tool("square", {"value": 12})
        print("Structured result:", result.structured_content)
        print("Tool failed:", result.is_error)


if __name__ == "__main__":
    anyio.run(main)