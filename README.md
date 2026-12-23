# Lesson 0: MCP mental model

MCP is a protocol that lets an AI host connect to capability-providing servers in a consistent way.

```text
You -> Host application (model + UI + policy)
          | MCP client connection(s)
          +---- MCP server A (tools, resources, prompts)
          +---- MCP server B (tools, resources, prompts)
```

- **Host:** the application the user interacts with. It may use a model, but MCP does not prescribe one.
- **Client:** the protocol component inside the host. A host typically creates one client connection per server.
- **Server:** your program. It advertises capabilities and handles protocol requests; it does not talk directly to the model.
- **Transport:** how messages travel. `stdio` is common for a local server launched by a host. Streamable HTTP is for network services.

## Three primitives

| Primitive | Usually selected by | Typical use | Think of it as |
| --- | --- | --- | --- |
| Tool | The model, through the host | Search, calculate, create a record | An action |
| Resource | The host/application | Read a document, retrieve reference data | Context to read |
| Prompt | The user | A reusable task template | A saved prompt |

The host decides whether a tool call is allowed and whether to ask for confirmation. Tool annotations are hints, not access control. Servers must still validate inputs and enforce their own permissions.

## What happens during a tool call

1. The client initializes a connection and negotiates protocol capabilities.
2. The client asks the server to list tools; each tool includes a name, description, and JSON Schema input contract.
3. The host gives suitable tool descriptions to its model.
4. The model proposes a tool call. The host can approve, reject, or edit it.
5. The client sends the call to the server. The server validates and runs it, then returns content and possibly structured data.
6. The host gives the result back to the model or the user.

## What travels over the wire

MCP messages use JSON-RPC. The SDK handles framing, IDs, negotiation, and validation, but recognizing the message shapes makes debugging much easier. This abbreviated example leaves out optional fields and uses a placeholder protocol version; the client and server negotiate a version during initialization.

```json
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"<supported-version>","capabilities":{},"clientInfo":{"name":"study-host","version":"1.0"}}}
```

The server responds with its supported capabilities and identity. The client then sends an `notifications/initialized` notification. It can discover tools with `tools/list` and invoke one with a request like this:

```json
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"add_numbers","arguments":{"first":19,"second":23}}}
```

A successful response includes a `result` containing content for the model and may include `structuredContent` for application code. A tool-level failure is a result with `isError: true`; a JSON-RPC error is a protocol/request failure. The SDK turns these into typed Python values, which is why lesson 2 prints `structured_content` and `is_error` separately.

## Run the lessons in sequence

Run the commands below from the `MCP/lessons` directory:

```bash
cd MCP/lessons
```

The examples use the MCP SDK and pytest. Create a virtual environment and
install the dependencies with:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

After activation, run the examples with `python` rather than `uv run`.
If you use the project environment instead, run `uv run` as shown below.

### Lesson 1: create the smallest MCP server

File: [01_first_server.py](01_first_server.py)

Concepts:

- `MCPServer`
- Tool registration with `@mcp.tool()`
- Python type hints becoming MCP input schemas
- Direct server execution

Start the server in MCP Inspector:

```bash
uv run mcp dev 01_first_server.py
```

In Inspector, discover `add_numbers` and `sub_numbers`, then call each tool.
The server file can also be started directly:

```bash
uv run python 01_first_server.py
```

Direct execution uses stdio and waits for a host; it does not print a menu.

### Lesson 2: connect a stdio client to a server

File: [02_stdio_client.py](02_stdio_client.py)

Concepts:

- `StdioServerParameters`
- Starting a server subprocess
- MCP initialization
- Tool discovery
- Calling a tool and checking `is_error`

Run the client:

```bash
uv run python 02_stdio_client.py
```

The client automatically starts `01_first_server.py`, discovers its tools, and
calls `sub_numbers`. You do not need to start Lesson 1 separately.

### Lesson 3: add descriptions and validation to tool schemas

File: [03_tool_schemas.py](03_tool_schemas.py)

Concepts:

- `Annotated` and Pydantic `Field`
- Description, minimum, maximum, and length constraints
- `Literal` for allowed values
- `ToolError` for expected tool failures

Start the server in MCP Inspector:

```bash
uv run mcp dev 03_tool_schemas.py
```

Try:

- `find_items` with a valid query and category
- `find_items` with a query that is too short
- `find_items` with a limit outside the allowed range
- `divide` with a nonzero denominator
- `divide` with a denominator of zero

### Lesson 4: resources and prompts

Files:

- [04_resources_prompts_server.py](04_resources_prompts_server.py)
- [04_resources_prompts_client.py](04_resources_prompts_client.py)

Concepts:

- MCP resources and resource templates
- Reading resource context
- MCP prompts and prompt arguments
- A client launching a stdio server
- Resources and prompts are not action tools

Run the client:

```bash
uv run python 04_resources_prompts_client.py
```

The client automatically starts `04_resources_prompts_server.py`. It discovers
the `guide://{topic}` resource template, reads the `tools` guide, and requests
the `explain_mcp_topic` prompt.

To inspect the server in MCP Inspector instead:

```bash
uv run mcp dev 04_resources_prompts_server.py
```

### Lesson 5: test an MCP server in process

Files:

- [05_testing_server.py](05_testing_server.py)
- [05_testing_test_server.py](05_testing_test_server.py)

Concepts:

- In-process MCP connections
- Testing tool discovery
- Testing tool calls
- Checking structured results and errors
- No subprocess or network transport

Run the test:

```bash
uv run pytest -q 05_testing_test_server.py
```

`05_testing_server.py` is imported by the test and is not a standalone
entry point. It defines the `multiply` tool used by the test.

### Lesson 6: Streamable HTTP transport

Files:

- [06_http_transport_server.py](06_http_transport_server.py)
- [06_http_transport_client.py](06_http_transport_client.py)

Concepts:

- Streamable HTTP transport
- A server listening on a network port
- A separate client process
- Loopback-only binding
- The same MCP tool call over a different transport

Start the server in one terminal:

```bash
uv run python 06_http_transport_server.py
```

The server listens on `http://127.0.0.1:8000/mcp`. In a second terminal,
run the client:

```bash
cd MCP/lessons
uv run python 06_http_transport_client.py
```

The client calls `square` with `12` and prints its structured result.

## Suggested sequence

1. Run Lesson 1 in Inspector and inspect the generated schemas.
2. Run Lesson 2 to see a client launch and call Lesson 1.
3. Run Lesson 3 and test valid and invalid tool inputs.
4. Run Lesson 4's client, then inspect its server in Inspector.
5. Run Lesson 5's test to see in-process MCP testing.
6. Run Lesson 6's server and client in separate terminals.