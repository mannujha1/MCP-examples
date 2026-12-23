"""Lesson 6 server: expose one tool over Streamable HTTP.

Unlike stdio, HTTP listens on a port and can serve remote clients. This example
binds to loopback (`127.0.0.1`) so it is only reachable from this computer.
"""

from mcp.server import MCPServer

mcp = MCPServer("HTTP Calculator")


@mcp.tool()
def square(value: int) -> int:
    """Return the square of an integer as a structured tool result."""
    return value * value


if __name__ == "__main__":
    # Streamable HTTP is the current HTTP transport for new MCP services.
    mcp.run(transport="streamable-http", host="127.0.0.1", port=8000)