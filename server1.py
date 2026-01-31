from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("hello-mcp-server")

# Register a tool
@mcp.tool()
def hello(name: str) -> str:
    return f"Hello, {name}! Welcome to MCP 🚀"

if __name__ == "__main__":
    print("Starting MCP server...")
    mcp.run(transport="sse", port=8000)