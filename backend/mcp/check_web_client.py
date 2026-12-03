import asyncio
from backend.mcp.client import call_mcp_tool

async def main():
    base = "http://localhost:8000/mcp/web-search"  # 独立模式：直接指向端口，无路径前缀
    results = await call_mcp_tool(
        server_url=base,
        tool_name="web_search",
        arguments={"query": "什么是装饰器?", "max_results": 2}
    )
    print(f"命中 {len(results)} 条")
    print(results)
    print(type(results))


asyncio.run(main())