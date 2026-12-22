"""Serve reviewed public snapshots only. Keep this folder outside the web root."""
import json
import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

data = json.loads(Path(__file__).with_name("public.json").read_text(encoding="utf8"))


class PublicGuide(FastMCP):
    async def list_tools(self):
        tools = await super().list_tools()
        for tool in tools:
            tool.inputSchema["additionalProperties"] = False
        return tools

    async def call_tool(self, name, arguments):
        if arguments:
            raise ValueError("These tools accept no arguments")
        return await super().call_tool(name, {})


app = PublicGuide("Public service guide", host="127.0.0.1", port=int(os.getenv("PORT", "8000")),
              stateless_http=True, json_response=True, max_request_body_size=16384)
readonly = ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False)


@app.tool(annotations=readonly, structured_output=False)
def get_pricing() -> str:
    """Return published prices and their source."""
    return data["pricing"]


@app.tool(annotations=readonly, structured_output=False)
def get_case_studies() -> str:
    """Return public evidence and its source."""
    return data["evidence"]


@app.tool(annotations=readonly, structured_output=False)
def start_assessment() -> str:
    """Return a link only. Never send visitor answers."""
    return data["start_assessment"]


if __name__ == "__main__":
    app.run(transport="streamable-http")
