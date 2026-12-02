"""
MCP interface for area calculations

uv add fastmcp
"""
from typing import Annotated

from fastmcp import FastMCP

from core import Shape, calculate_shape_area
from workflow import SimpleMathFunctions


mcp = FastMCP(
    "Area Calculator",
    instructions="tools for geometric shapes"
)

@mcp.tool
def hello(name: str) -> str:
    """sends a greeting"""
    return f"hello {name}"


@mcp.tool
def calc_fibonacci(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a+b
    return a


@mcp.tool
def calculate_area(
    name: Annotated[Shape, "the 2D shape for which the area is calculated"],
    size: Annotated[int, "the size (edge length or radius) in meters"]
    ) -> float:
    """calculates the area of a shape in square meters"""
    mfunc = SimpleMathFunctions()
    result = calculate_shape_area(name, size, mfunc)
    return result


from pydantic import BaseModel

class ShapeResult(BaseModel):
    name: str
    size: int
    area: float


@mcp.resource("info://biggest_shape/{size}")
def biggest_shape(size: int) -> str:
    """biggest shape we found so far"""
    print("CALCULATING")
    sr = ShapeResult(name="hyperbolic_trapezoid", size=size, area=size ** 3)
    return str(sr.model_dump_json())


@mcp.prompt("/bodies/{n}")
def bodies(n) -> str:
    return f"""list names of {n} 3D bodies. nothing else"""


if __name__ == "__main__":
    # TODO: check reload option
    mcp.run(transport="http", host="127.0.0.1", port=8001)