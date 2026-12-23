"""Lesson 4 client: read a resource template and request a prompt.

Run this file to see the client discover the template, fill its URI parameter,
and ask the server to render a user-invoked prompt.
"""

import sys
from pathlib import Path

import anyio
from mcp import Client, StdioServerParameters
from mcp.types import TextResourceContents

SERVER_PATH = Path(__file__).with_name("04_resources_prompts_server.py")


async def main() -> None:
    """Connect over stdio and demonstrate resource and prompt requests."""
    server = StdioServerParameters(command=sys.executable, args=[str(SERVER_PATH)])
    async with Client(server) as client:
        resources = await client.list_resource_templates()
        print("Resource templates:", [item.uri_template for item in resources.resource_templates])

        guide = await client.read_resource("guide://tools")
        for content in guide.contents:
            # Resource contents can be text or binary, so narrow the union first.
            if isinstance(content, TextResourceContents):
                print("Resource:", content.text)

        prompt = await client.get_prompt("explain_mcp_topic", {"topic": "resources"})
        print("Prompt:", prompt.messages[0].content.text)


if __name__ == "__main__":
    anyio.run(main)