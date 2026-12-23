"""Lesson 1: create the smallest useful MCP server.

`MCPServer` collects capabilities. The `@mcp.tool()` decorator publishes a
Python function as a tool, and its type hints become the input schema. Run this
file with `mcp dev` to inspect and call the tool in MCP Inspector.
"""

from mcp.server import MCPServer

mcp = MCPServer("First Python MCP Server")


@mcp.tool()
def add_numbers(first: int, second: int) -> int:
    """Add two whole numbers and return their sum to the connected client."""
    return first + second

@mcp.tool()
def sub_numbers(first: int, second: int) -> int:
    """Subtract the second number from the first and return the result."""
    return first - second

if __name__ == "__main__":
    # A host normally starts the server; this guard also supports direct runs.
    mcp.run()