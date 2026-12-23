"""Lesson 4: compare MCP resources, prompts, and tools.

Resources give the host data to read, and this URI is a template because it has
the `{topic}` parameter. Prompts build reusable messages when the user asks for
one. Neither is an action tool selected by the model.
"""

from mcp.server import MCPServer

mcp = MCPServer("Resources and Prompts")
GUIDES = {
    "tools": "Tools let a model request an action. Validate inputs and protect side effects.",
    "resources": "Resources provide data for a host to read and add to model context.",
    "prompts": "Prompts are reusable templates that a user can choose and fill in.",
}


@mcp.resource("guide://{topic}")
def read_guide(topic: str) -> str:
    """Return reference text for a topic through a read-only resource URI."""
    return GUIDES.get(topic.casefold(), "No guide exists for that topic.")


@mcp.prompt()
def explain_mcp_topic(topic: str, audience: str = "beginner") -> str:
    """Build a reusable explanation message for the user-selected topic."""
    return (
        f"Explain {topic} in MCP to a {audience}. Use a small Python example, "
        "then give one experiment the reader can run."
    )


if __name__ == "__main__":
    # The host or Inspector communicates with this server over stdio by default.
    mcp.run()