"""Tests showing that an MCP client can exercise a server without a process."""

import pytest
from mcp import Client
from importlib import import_module

mcp = import_module("05_testing_server").mcp


@pytest.fixture
def anyio_backend() -> str:
    """Use asyncio as the async runtime for this test module."""
    return "asyncio"


@pytest.mark.anyio
async def test_multiply_is_discoverable_and_callable() -> None:
    """Check both tool discovery and its structured result over MCP."""
    # Passing the server object creates an in-memory connection for fast tests.
    async with Client(mcp, raise_exceptions=True) as client:
        listed = await client.list_tools()
        assert [tool.name for tool in listed.tools] == ["multiply"]

        result = await client.call_tool("multiply", {"first": 6, "second": 7})
        assert result.is_error is False
        assert result.structured_content == {"result": 42}