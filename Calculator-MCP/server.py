import asyncio
import math
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

app = Server("calculator-mcp")


@app.list_tools()
async def list_tools() -> list[Tool]:
    """
    This function tells MCP clients (like Claude) what tools are available.
    Each tool needs:
    - name: unique identifier
    - description: what it does (helps Claude know when to use it)
    - inputSchema: defines what parameters the tool accepts (using JSON Schema)
    """
    return [
        # BASIC OPERATIONS
        Tool(
            name="add",
            description="Add two or more numbers together",
            inputSchema={
                "type": "object",
                "properties": {
                    "numbers": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "List of numbers to add",
                        "minItems": 2
                    }
                },
                "required": ["numbers"]
            }
        ),
        
        Tool(
            name="subtract",
            description="Subtract the second number from the first (a - b)",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "Number to subtract from"},
                    "b": {"type": "number", "description": "Number to subtract"}
                },
                "required": ["a", "b"]
            }
        ),
        
        Tool(
            name="multiply",
            description="Multiply two or more numbers together",
            inputSchema={
                "type": "object",
                "properties": {
                    "numbers": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "List of numbers to multiply",
                        "minItems": 2
                    }
                },
                "required": ["numbers"]
            }
        ),
        
        Tool(
            name="divide",
            description="Divide the first number by the second (a / b)",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "Dividend (number to be divided)"},
                    "b": {"type": "number", "description": "Divisor (number to divide by)"}
                },
                "required": ["a", "b"]
            }
        ),
        
        # ADVANCED OPERATIONS
        Tool(
            name="power",
            description="Raise a number to a power (a^b)",
            inputSchema={
                "type": "object",
                "properties": {
                    "base": {"type": "number", "description": "Base number"},
                    "exponent": {"type": "number", "description": "Exponent/power"}
                },
                "required": ["base", "exponent"]
            }
        ),
        
        Tool(
            name="square_root",
            description="Calculate the square root of a number",
            inputSchema={
                "type": "object",
                "properties": {
                    "number": {"type": "number", "description": "Number to find square root of (must be non-negative)"}
                },
                "required": ["number"]
            }
        ),
        
        Tool(
            name="percentage",
            description="Calculate percentage (what is x% of y?)",
            inputSchema={
                "type": "object",
                "properties": {
                    "percent": {"type": "number", "description": "Percentage value"},
                    "of_number": {"type": "number", "description": "Number to calculate percentage of"}
                },
                "required": ["percent", "of_number"]
            }
        ),
        
        Tool(
            name="average",
            description="Calculate the average (mean) of multiple numbers",
            inputSchema={
                "type": "object",
                "properties": {
                    "numbers": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "List of numbers to average",
                        "minItems": 1
                    }
                },
                "required": ["numbers"]
            }
        ),
        
        Tool(
            name="modulo",
            description="Calculate the remainder when dividing a by b (a % b)",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "Dividend"},
                    "b": {"type": "number", "description": "Divisor"}
                },
                "required": ["a", "b"]
            }
        ),
        
        Tool(
            name="absolute",
            description="Get the absolute value of a number (removes negative sign)",
            inputSchema={
                "type": "object",
                "properties": {
                    "number": {"type": "number", "description": "Number to get absolute value of"}
                },
                "required": ["number"]
            }
        ),
        
        # STATISTICAL OPERATIONS
        Tool(
            name="min_max",
            description="Find the minimum and maximum values in a list of numbers",
            inputSchema={
                "type": "object",
                "properties": {
                    "numbers": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "List of numbers",
                        "minItems": 1
                    }
                },
                "required": ["numbers"]
            }
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """
    This function is called when Claude wants to use one of your tools.
    It receives:
    - name: which tool to run
    - arguments: the parameters passed to the tool
    
    It must return a list of TextContent objects with the results.
    """
    
    try:
        # BASIC OPERATIONS
        if name == "add":
            numbers = arguments["numbers"]
            result = sum(numbers)
            return [TextContent(
                type="text",
                text=f"Sum of {numbers} = {result}"
            )]
        
        elif name == "subtract":
            a = arguments["a"]
            b = arguments["b"]
            result = a - b
            return [TextContent(
                type="text",
                text=f"{a} - {b} = {result}"
            )]
        
        elif name == "multiply":
            numbers = arguments["numbers"]
            result = 1
            for num in numbers:
                result *= num
            return [TextContent(
                type="text",
                text=f"Product of {numbers} = {result}"
            )]
        
        elif name == "divide":
            a = arguments["a"]
            b = arguments["b"]
            
            # Handle division by zero
            if b == 0:
                return [TextContent(
                    type="text",
                    text="Error: Cannot divide by zero!"
                )]
            
            result = a / b
            return [TextContent(
                type="text",
                text=f"{a} ÷ {b} = {result}"
            )]
        
        # ADVANCED OPERATIONS
        elif name == "power":
            base = arguments["base"]
            exponent = arguments["exponent"]
            result = math.pow(base, exponent)
            return [TextContent(
                type="text",
                text=f"{base}^{exponent} = {result}"
            )]
        
        elif name == "square_root":
            number = arguments["number"]
            
            # Handle negative numbers
            if number < 0:
                return [TextContent(
                    type="text",
                    text="Error: Cannot calculate square root of a negative number!"
                )]
            
            result = math.sqrt(number)
            return [TextContent(
                type="text",
                text=f"√{number} = {result}"
            )]
        
        elif name == "percentage":
            percent = arguments["percent"]
            of_number = arguments["of_number"]
            result = (percent / 100) * of_number
            return [TextContent(
                type="text",
                text=f"{percent}% of {of_number} = {result}"
            )]
        
        elif name == "average":
            numbers = arguments["numbers"]
            result = sum(numbers) / len(numbers)
            return [TextContent(
                type="text",
                text=f"Average of {numbers} = {result}"
            )]
        
        elif name == "modulo":
            a = arguments["a"]
            b = arguments["b"]
            
            if b == 0:
                return [TextContent(
                    type="text",
                    text="Error: Cannot calculate modulo with divisor of zero!"
                )]
            
            result = a % b
            return [TextContent(
                type="text",
                text=f"{a} mod {b} = {result}"
            )]
        
        elif name == "absolute":
            number = arguments["number"]
            result = abs(number)
            return [TextContent(
                type="text",
                text=f"|{number}| = {result}"
            )]
        
        # STATISTICAL OPERATIONS
        elif name == "min_max":
            numbers = arguments["numbers"]
            min_val = min(numbers)
            max_val = max(numbers)
            return [TextContent(
                type="text",
                text=f"In {numbers}:\nMinimum = {min_val}\nMaximum = {max_val}"
            )]
        
        else:
            # This shouldn't happen, but handle unknown tools gracefully
            raise ValueError(f"Unknown tool: {name}")
    
    except Exception as e:
        # Catch any unexpected errors and return them as text
        return [TextContent(
            type="text",
            text=f"Error executing {name}: {str(e)}"
        )]

# =============================================================================
# SERVER STARTUP
# =============================================================================

async def main():
    """
    Main entry point for the MCP server.
    This sets up the server to communicate via STDIO (standard input/output)
    which is how MCP clients like Claude Desktop communicate with local servers.
    """
    # stdio_server() creates the communication channels
    async with stdio_server() as (read_stream, write_stream):
        # Run the server with the communication streams
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )

# This is the Python idiom for "run this when the script is executed directly"
if __name__ == "__main__":
    # asyncio.run() starts the async event loop and runs our main function
    asyncio.run(main())