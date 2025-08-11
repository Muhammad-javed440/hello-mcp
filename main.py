from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="hello-mcp", stateless_http=True)

@mcp.tool(name="search_online", description="Search online for a query")
def search_online(query: str):
    """Search online for a query."""
    return {"query": query, "result": "Search results for " + query}



# Transport layer for the MCP server
mcp_app = mcp.streamable_http_app()
