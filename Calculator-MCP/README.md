# 🧮 Calculator MCP Server

A comprehensive calculator built as an MCP (Model Context Protocol) server that provides Claude Desktop with powerful mathematical computation capabilities.

## ✨ Features

This calculator MCP server provides **11 different tools**:

### Basic Operations
- **add** - Add multiple numbers together
- **subtract** - Subtract one number from another
- **multiply** - Multiply multiple numbers
- **divide** - Divide with zero-check protection

### Advanced Operations
- **power** - Raise numbers to any power (a^b)
- **square_root** - Calculate square roots with negative number protection
- **percentage** - Calculate percentages (x% of y)
- **modulo** - Get remainders from division
- **absolute** - Get absolute values

### Statistical Operations
- **average** - Calculate mean of multiple numbers
- **min_max** - Find minimum and maximum values

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- uv (Python package manager)
- Claude Desktop

### Installation

1. **Clone or download this repository**

2. **Navigate to the project directory:**
```powershell
cd calculator-mcp-server
```

3. **Create and activate virtual environment:**
```powershell
uv venv
.venv\Scripts\activate  # Windows
```

4. **Install dependencies:**
```powershell
uv add mcp
```

5. **Test the server:**
```powershell
npx @modelcontextprotocol/inspector python server.py
```

### Connect to Claude Desktop

1. Open Claude Desktop config:
```powershell
notepad %APPDATA%\Claude\claude_desktop_config.json
```

2. Add this configuration (update the path!):
```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": [
        "C:\\Users\\YourUsername\\Path\\To\\calculator-mcp-server\\server.py"
      ]
    }
  }
}
```

3. Restart Claude Desktop

4. Look for the 🔨 icon and verify "calculator" appears

## 💡 Example Usage in Claude

Once connected, you can ask Claude things like:

- "Add 15, 27, and 33 together"
- "What's 144 divided by 12?"
- "Calculate 2 to the power of 10"
- "What's the square root of 625?"
- "Find 25% of 400"
- "What's the average of 10, 20, 30, 40, 50?"
- "Find the min and max of 5, -3, 12, 8, -1"

Claude will automatically use the appropriate calculator tools!

## 📁 Project Structure

```
calculator-mcp-server/
├── server.py              # Main MCP server code
├── SETUP_GUIDE.md        # Detailed setup instructions
├── README.md             # This file
└── requirements.txt      # Python dependencies
```

## 🎓 Learning Resources

### Understanding the Code

The `server.py` file is heavily commented to help you learn. Key sections:

1. **Server Setup** - Creating the MCP server instance
2. **Tool Definitions** - Declaring available tools with schemas
3. **Tool Implementations** - The actual calculation logic
4. **Error Handling** - Gracefully handling edge cases
5. **Server Startup** - Initializing STDIO communication

### Key MCP Concepts

- **Tools**: Functions that Claude can call
- **JSON Schema**: Describes what parameters tools accept
- **STDIO Transport**: How Claude Desktop communicates with local servers
- **Async/Await**: Python's asynchronous programming model

## 🔧 Customization Ideas

Want to extend this calculator? Try adding:

1. **Trigonometry**: sin, cos, tan functions
2. **Logarithms**: log, ln, log10
3. **Factorials**: Calculate n!
4. **Combinations/Permutations**: nCr, nPr
5. **Currency Conversion**: Real-time exchange rates
6. **Unit Conversions**: Temperature, distance, weight
7. **Matrix Operations**: Add, multiply matrices
8. **Complex Numbers**: Operations on complex numbers

## 🐛 Troubleshooting

### Server not appearing in Claude Desktop?
- Verify config file path uses `\\` (double backslashes)
- Ensure you restarted Claude Desktop completely
- Check logs in `%APPDATA%\Claude\logs`

### Python errors?
- Activate virtual environment: `.venv\Scripts\activate`
- Reinstall dependencies: `uv add mcp`
- Verify Python 3.10+: `python --version`

### Need better error messages?
Run with the inspector:
```powershell
npx @modelcontextprotocol/inspector python server.py
```

## 📚 Additional Resources

- [MCP Documentation](https://modelcontextprotocol.io)
- [Python MCP SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP Servers Examples](https://github.com/modelcontextprotocol/servers)
- [Free MCP Course](https://learn.deeplearning.ai/courses/mcp-build-rich-context-ai-apps-with-anthropic)

## 🤝 Contributing

Feel free to extend this calculator with additional operations! The code structure makes it easy to add new tools.

## 📄 License

MIT License - feel free to use and modify as needed.

---

**Built with ❤️ as a learning project for MCP beginners**