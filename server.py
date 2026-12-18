from mcp.server.fastmcp import FastMCP


mcp = FastMCP("Budget Notes")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers and return their sum."""
    return a + b

@mcp.tool()
def multiply(a: int, b: int ) -> int:
    """multiply two integers and return their product."""
    return a * b

if __name__ == "__main__":
    mcp.run(transport="stdio")
