import asyncio
import json
import sys
import threading
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport

from Utilities.utilities import log

SERVER_FILE = str(Path("mcp_servers/utilityServer.py").resolve())

TOOLS = []        # the MCP tools, in the format our model reads
NAMES = set()     # the names of those tools, for the router

# Global variables
_loop   = None
_client = None


# Hand a job to the helper thread, and wait here for the answer
def _run(coroutine):
    return asyncio.run_coroutine_threadsafe(coroutine, _loop).result()


# Pull the plain text out of a tool result
def _result_to_text(result):
    parts = []
    for item in result.content:
        if item.type == "text":
            parts.append(item.text)
    return "\n".join(parts).strip()


# Turn an MCP tool into the format our model expects
def _to_openai_tool(tool):
    return {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description,
            "parameters": tool.input_schema,
        },
    }


async def _connect():
    transport = StdioTransport(command=sys.executable, args=[SERVER_FILE], keep_alive=False)
    client    = Client(transport)
    await client.__aenter__()      # open the connection, and leave it open
    return client


# Start the helper thread, connect to the server, and discover its tools
def start():
    global _loop, _client

    _loop = asyncio.new_event_loop()
    threading.Thread(target=_loop.run_forever, daemon=True).start()

    _client = _run(_connect())

    for tool in _run(_client.list_tools()):
        TOOLS.append(_to_openai_tool(tool))
        NAMES.add(tool.name)


# Run one tool on the server, the same job tools.run_tool does for local tools
def run_tool(tool_call):
    func_name = tool_call.function.name

    try:
        arguments = json.loads(tool_call.function.arguments or "{}")
        log(f"🔌 {func_name}({arguments})  [via MCP]")
        result = _run(_client.call_tool(func_name, arguments))
        text = _result_to_text(result)
        if result.is_error:
            text = f"Error while running {func_name} : {text}"
    except Exception as e:
        text = f"Error while running {func_name} : {e}"

    log(f"   ↳ {text}")
    return text


# Close the connection, so the server stops
def stop():
    global _client

    if _client is not None:
        try:
            _run(_client.__aexit__(None, None, None))
        except Exception as e:
            log(f"Could not close the MCP connection cleanly: {e}")
        _client = None
