from mcp.server.fastmcp import FastMCP

mcp = FastMCP("http server")

@mcp.tool()
def greetings(name: str) -> str:
    "Send a greeting"
    return f"Hellooooo {name}"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")