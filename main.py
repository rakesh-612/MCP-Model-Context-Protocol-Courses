import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

print(os.getenv("LANGSMITH_PROJECT"))

async def main():
    print("Hello from mcp-model-context-protocol-course!")


if __name__ == "__main__":
    asyncio.run(main())
