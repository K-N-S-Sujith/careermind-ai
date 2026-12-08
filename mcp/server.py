from mcp.prompts import MCP_PROMPT_REGISTRY
from mcp.resources import MCP_RESOURCE_REGISTRY
from mcp.tools import MCP_TOOL_REGISTRY


class MCPServer:
    """Lightweight MCP server exposing CareerMind AI tools, resources, and prompts."""

    def __init__(self):
        self.tools = dict(MCP_TOOL_REGISTRY)
        self.resources = dict(MCP_RESOURCE_REGISTRY)
        self.prompts = dict(MCP_PROMPT_REGISTRY)

    def list_tools(self) -> list[dict]:
        return [
            {"name": name, "description": info["description"]}
            for name, info in self.tools.items()
        ]

    def call_tool(self, name: str, arguments: dict | None = None):
        if name not in self.tools:
            raise ValueError(f"Unknown MCP tool: {name}")

        handler = self.tools[name]["handler"]
        return handler(**(arguments or {}))

    def list_resources(self) -> list[dict]:
        return [
            {
                "uri": uri,
                "name": info["name"],
                "description": info["description"],
            }
            for uri, info in self.resources.items()
        ]

    def read_resource(self, uri: str) -> dict:
        if uri not in self.resources:
            raise ValueError(f"Unknown MCP resource: {uri}")

        return self.resources[uri]["handler"]()

    def list_prompts(self) -> list[dict]:
        return [
            {"name": name, "description": info["description"]}
            for name, info in self.prompts.items()
        ]

    def get_prompt(self, name: str, arguments: dict | None = None) -> str:
        if name not in self.prompts:
            raise ValueError(f"Unknown MCP prompt: {name}")

        return self.prompts[name]["handler"](**(arguments or {}))

    def handle_request(self, request: dict) -> dict:
        """Handle a JSON-RPC style MCP request."""
        method = request.get("method")
        params = request.get("params", {})

        if method == "tools/list":
            return {"tools": self.list_tools()}
        if method == "tools/call":
            result = self.call_tool(params["name"], params.get("arguments", {}))
            return {"result": result}
        if method == "resources/list":
            return {"resources": self.list_resources()}
        if method == "resources/read":
            return self.read_resource(params["uri"])
        if method == "prompts/list":
            return {"prompts": self.list_prompts()}
        if method == "prompts/get":
            prompt = self.get_prompt(params["name"], params.get("arguments", {}))
            return {"prompt": prompt}

        raise ValueError(f"Unsupported MCP method: {method}")


def create_mcp_server() -> MCPServer:
    return MCPServer()
