# MCP Servers

A collection of [Model Context Protocol (MCP)](https://modelcontextprotocol.io) servers that extend Claude Desktop with custom tools and capabilities.

## Servers

| Server | Description |
|--------|-------------|
| [Calculator-MCP](./Calculator-MCP) | A comprehensive calculator with 11 mathematical tools — basic arithmetic, advanced operations, and statistics |
| [Weather-MCP](./Weather-MCP) | Real-time weather and forecasts for any city worldwide, powered by Open-Meteo (no API key required) |

## What is MCP?

MCP (Model Context Protocol) lets you build servers that give Claude Desktop access to custom tools, data sources, and APIs. Each server in this repo is standalone and can be connected to Claude Desktop independently.

## Getting Started

Each server has its own `README.md` with setup instructions. In general:

1. Navigate into the server folder
2. Create a virtual environment: `uv venv`
3. Install dependencies: `uv add mcp`
4. Add the server to your Claude Desktop config (`%APPDATA%\Claude\claude_desktop_config.json`)

## Resources

- [MCP Documentation](https://modelcontextprotocol.io)
- [Python MCP SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP Example Servers](https://github.com/modelcontextprotocol/servers)
