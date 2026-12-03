import asyncio
from backend.mcp.client import call_mcp_tool,list_mcp_tools

async def main():
    base = "http://localhost:8009"  # 独立模式：直接指向端口，无路径前缀
    tools = await list_mcp_tools(server_url=base)
    print(tools)
    results = await call_mcp_tool(
        server_url=base,
        tool_name="add",
        arguments={"a": 1, "b": 2}
    )
    print(results)


asyncio.run(main())