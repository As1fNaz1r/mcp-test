from fastmcp import FastMCP
import random

# Initialize server
mcp = FastMCP("Simple Calculator Server")

# Add tools
@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b

@mcp.tool()
def generate_random_number(min_val: int, max_val: int) -> int:
    """Generate a random number in the given range"""
    return random.randint(min_val, max_val)

# Add resource
@mcp.resource("server://info")
def get_server_info() -> str:
    """Get server information"""
    return "This is a simple calculator server"

# Run with default STDIO transport for development
if __name__ == "__main__":
    mcp.run()