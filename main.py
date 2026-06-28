import asyncio
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_core.messages import HumanMessage
from langchain_mcp_adapters.tools import load_mcp_tools

load_dotenv()

print(os.getenv("LANGSMITH_PROJECT"))

llm = ChatGroq(model="llama-3.3-70b-versatile")

stdio_server_params = StdioServerParameters(
    command="python",
    args=["D:\A.Projects\Python\MCP-Model-Context-Protocol-Courses\servers\math.server.py"],
)


async def main():
    print("Hello from mcp-model-context-protocol-course!")
    async with stdio_client(stdio_server_params) as (read,write):    
        async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("session initialized")
            tools = await load_mcp_tools(session)

            agent = create_agent(llm,tools)

            result = await agent.ainvoke({"messages": [HumanMessage(content="What is 500.195 + 2.456?")]})
            print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
