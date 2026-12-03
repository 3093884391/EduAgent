from mcp.server.mcpserver import MCPServer

mcp = MCPServer(name="addserver")

@mcp.tool()
async def add(a: int, b: int)->int:
    """把两个数相加"""
    return a + b

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(mcp.streamable_http_app(stateless_http=True, json_response=True, ), host="0.0.0.0", port=8009)
