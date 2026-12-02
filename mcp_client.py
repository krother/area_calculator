"""
MCP client for the area calculator service (see mcp_service.py)

Start the server first: python mcp_service.py
"""

import asyncio

from fastmcp import Client

SERVER_URL = "http://127.0.0.1:8001/mcp"


async def calculate_area(shape: str, size: int) -> float:
    async with Client(SERVER_URL) as client:
        result = await client.call_tool("calculate_area", {"name": shape, "size": size})
        return result.data


def main():
    shape = input("what shape would you like to calculate the area for? ")
    size = int(input("how big is the shape? "))
    area = asyncio.run(calculate_area(shape, size))
    print(f"The area of the {shape} is {area}")


if __name__ == "__main__":
    main()
