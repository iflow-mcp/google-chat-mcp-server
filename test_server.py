# test_server.py - 简化版本用于测试
import sys
from fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("GoogleChatMCP")

# Add a simple tool for testing
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def hello(name: str = "World") -> str:
    """Say hello to someone"""
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run()