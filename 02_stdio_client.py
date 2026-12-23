"""Lesson 2: connect a Python MCP client to a server subprocess.

The client launches lesson 1 over stdio, discovers its tools, and calls one.
This is the same transport pattern used by local desktop and editor hosts.
"""

import sys
from pathlib import Path

import anyio
from mcp import Client, StdioServerParameters

SERVER_PATH = Path(__file__).with_name("01_first_server.py")


async def main() -> None:
    """Start the server process, make MCP requests, then close the connection."""
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)],
    )

    # Entering the context starts the subprocess and completes MCP initialization.
    async with Client(server) as client:
        tools = await client.list_tools()
        print("Discovered tools:", [tool.name for tool in tools.tools])

        result = await client.call_tool("sub_numbers", {"first": 23, "second": 19})
        # Structured content is convenient for application code; is_error must
        # be checked before treating a tool result as successful.
        print("Structured result:", result.structured_content)
        print("Tool failed:", result.is_error)



if __name__ == "__main__":
    anyio.run(main)