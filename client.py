import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    params = StdioServerParameters(
        command = sys.executable,
        args=["server.py"]
    )
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            '''for tool in tools.tools:
                print(tool.name)
                print(tool.description)
                print(tool.inputSchema)'''

            result  = await session.call_tool("divide", arguments={"a":2,"b":3})
            print("1------->",result.content)
            result1  = await session.call_tool("multiply", arguments={"a":2,"b":3})
            print("2------->",result1.content)

if __name__ == "__main__":
    asyncio.run(main())
