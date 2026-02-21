# 🌤️ Weather MCP Server

An MCP server that gives Claude Desktop real-time weather data for any city in the world — powered by [Open-Meteo](https://open-meteo.com/). **No API key required.**

## ✨ Tools

| Tool | Description |
|------|-------------|
| `get_current_weather` | Current temperature, feels-like, humidity, wind speed & conditions for any city |
| `get_forecast` | Daily high/low temps + conditions for 1–7 days ahead |
| `get_weather_by_coordinates` | Current weather using exact latitude/longitude coordinates |

## 🚀 Setup

### 1. Navigate to this folder
```powershell
cd Weather-MCP
```

### 2. Create virtual environment & install dependencies
```powershell
uv venv
.venv\Scripts\activate
uv add mcp httpx
```

### 3. Test the server
```powershell
npx @modelcontextprotocol/inspector python server.py
```

### 4. Add to Claude Desktop

Open `%APPDATA%\Claude\claude_desktop_config.json` and add:

```json
{
  "mcpServers": {
    "weather": {
      "command": "C:\\Users\\YourUsername\\Desktop\\MCP-Servers\\Weather-MCP\\.venv\\Scripts\\python.exe",
      "args": [
        "C:\\Users\\YourUsername\\Desktop\\MCP-Servers\\Weather-MCP\\server.py"
      ]
    }
  }
}
```

Replace `YourUsername` with your actual Windows username. Restart Claude Desktop.

## 💬 Example Prompts

- "What's the weather like in Mumbai right now?"
- "Give me a 5-day forecast for Tokyo"
- "What's the weather at latitude 48.85, longitude 2.35?"
- "Will it rain in London this week?"
- "Compare the weather in New York and Los Angeles today"

## 🔧 How It Works

```
Claude → get_current_weather("Mumbai")
              ↓
    1. Geocoding API → lat/lon for Mumbai
    2. Weather API   → current conditions
              ↓
Claude ← Formatted weather report
```

Open-Meteo uses **WMO weather codes** internally; this server translates them into plain English descriptions.

## 📚 Resources

- [Open-Meteo Docs](https://open-meteo.com/en/docs)
- [MCP Documentation](https://modelcontextprotocol.io)
