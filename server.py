from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv


load_dotenv("./env")

# Create an MCP server
mcp = FastMCP(
    name="Calculator",
    host="0.0.0.0", # only used for SSE transport (localhost)
    port=8050 # only used for SSE transport (set this to any port)
)

# add a simple calculator tool -> (This can be anything, can be connecting DB, connecting slack and sending message.)
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b

#  run the server
if __name__ == "__main__":
    transport = "sse"
    if transport == "stdio":
        print("Running server with stdio transport")
        mcp.run(transport="stdio")
    elif transport == "sse":
        print("Running server with sse transport")
        mcp.run(transport="sse")
    else:
        raise ValueError(f"Unknown transport: {transport}")
