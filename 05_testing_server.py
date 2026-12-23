"""A tiny calculator server used to learn in-process MCP tests."""

from mcp.server import MCPServer

mcp = MCPServer("Testable Calculator")


@mcp.tool()
def multiply(first: int, second: int) -> int:
    """Multiply two whole numbers and return the product to the client."""
    return first * second