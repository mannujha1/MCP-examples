"""Lesson 3: make tools easier for clients and models to call correctly.

This small inventory example shows how a tool can search for office and home
items by name and category. `Annotated` and Pydantic `Field` add descriptions
and bounds to generated input schemas. `Literal` restricts an argument to known
choices, while `ToolError` returns a useful, expected tool failure instead of
an unexplained crash.
"""

from typing import Annotated, Literal

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

mcp = MCPServer("Tool Schema Workshop")
ITEMS = [
    {"name": "Wireless Mouse", "category": "electronics"},
    {"name": "Mechanical Keyboard", "category": "electronics"},
    {"name": "Notebook", "category": "stationery"},
    {"name": "Desk Lamp", "category": "home"},
    {"name": "Coffee Mug", "category": "kitchen"},
    {"name": "Mug", "category": "kids kitchen"},
]


@mcp.tool()
def find_items(
    query: Annotated[str, Field(min_length=1, description="Text to find in an item name.")],
    category: Literal["electronics", "stationery", "home", "kitchen"] | None = None,
    limit: Annotated[int, Field(ge=1, le=10)] = 5,
) -> list[dict[str, str]]:
    """Find matching items, with an optional category and bounded result count.

    The Python types and Field constraints are also shown to the MCP client as
    the tool's JSON Schema input contract.
    """
    normalized_query = query.casefold()
    matches = [
        item
        for item in ITEMS
        if normalized_query in item["name"].casefold()
        and (category is None or item["category"] == category)
    ]
    return matches[:limit]


@mcp.tool()
def divide(numerator: float, denominator: float) -> float:
    """Divide two numbers, returning an expected error when the divisor is zero."""
    if denominator == 0:
        raise ToolError("The denominator must not be zero.")
    return numerator / denominator


if __name__ == "__main__":
    mcp.run()