import asyncio
import httpx
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# =============================================================================
# OPEN-METEO API
# Completely free, no API key required.
# Docs: https://open-meteo.com/en/docs
# =============================================================================

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL   = "https://api.open-meteo.com/v1/forecast"

# WMO Weather Interpretation Codes → human-readable description
WMO_CODES = {
    0:  "Clear sky",
    1:  "Mainly clear",
    2:  "Partly cloudy",
    3:  "Overcast",
    45: "Foggy",
    48: "Icy fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def describe_weather(code: int) -> str:
    """Convert a WMO weather code to a readable string."""
    return WMO_CODES.get(code, f"Unknown conditions (code {code})")


async def geocode(city: str) -> dict:
    """
    Convert a city name to latitude/longitude using Open-Meteo's geocoding API.
    Returns a dict with keys: name, country, latitude, longitude, timezone
    Raises ValueError if the city is not found.
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(
            GEOCODING_URL,
            params={"name": city, "count": 1, "language": "en", "format": "json"},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()

    results = data.get("results")
    if not results:
        raise ValueError(f"City '{city}' not found. Try a different spelling or a larger nearby city.")

    loc = results[0]
    return {
        "name":      loc.get("name", city),
        "country":   loc.get("country", ""),
        "latitude":  loc["latitude"],
        "longitude": loc["longitude"],
        "timezone":  loc.get("timezone", "auto"),
    }


# =============================================================================
# MCP SERVER
# =============================================================================

app = Server("weather-mcp")


@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        # ── Tool 1 ────────────────────────────────────────────────────────────
        Tool(
            name="get_current_weather",
            description=(
                "Get the current weather conditions for any city in the world. "
                "Returns temperature, feels-like temperature, humidity, wind speed, "
                "and a plain-English description of conditions."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, e.g. 'Mumbai', 'New York', 'London'"
                    }
                },
                "required": ["city"]
            }
        ),

        # ── Tool 2 ────────────────────────────────────────────────────────────
        Tool(
            name="get_forecast",
            description=(
                "Get a multi-day weather forecast for any city. "
                "Returns daily high/low temperatures and conditions for up to 7 days."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, e.g. 'Tokyo', 'Paris', 'Delhi'"
                    },
                    "days": {
                        "type": "integer",
                        "description": "Number of forecast days (1–7). Defaults to 5.",
                        "minimum": 1,
                        "maximum": 7,
                        "default": 5
                    }
                },
                "required": ["city"]
            }
        ),

        # ── Tool 3 ────────────────────────────────────────────────────────────
        Tool(
            name="get_weather_by_coordinates",
            description=(
                "Get current weather using exact latitude and longitude coordinates. "
                "Useful when you already know the coordinates of a location."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "latitude": {
                        "type": "number",
                        "description": "Latitude (-90 to 90)",
                        "minimum": -90,
                        "maximum": 90
                    },
                    "longitude": {
                        "type": "number",
                        "description": "Longitude (-180 to 180)",
                        "minimum": -180,
                        "maximum": 180
                    }
                },
                "required": ["latitude", "longitude"]
            }
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    try:
        # ── Tool 1: Current weather by city name ──────────────────────────────
        if name == "get_current_weather":
            city = arguments["city"]
            loc  = await geocode(city)

            async with httpx.AsyncClient() as client:
                response = await client.get(
                    WEATHER_URL,
                    params={
                        "latitude":  loc["latitude"],
                        "longitude": loc["longitude"],
                        "current":   [
                            "temperature_2m",
                            "apparent_temperature",
                            "relative_humidity_2m",
                            "wind_speed_10m",
                            "weather_code",
                        ],
                        "timezone": loc["timezone"],
                        "wind_speed_unit": "kmh",
                    },
                    timeout=10,
                )
                response.raise_for_status()
                data = response.json()

            c     = data["current"]
            units = data["current_units"]

            result = (
                f"Current weather in {loc['name']}, {loc['country']}\n"
                f"{'─' * 40}\n"
                f"Conditions   : {describe_weather(c['weather_code'])}\n"
                f"Temperature  : {c['temperature_2m']}{units['temperature_2m']}\n"
                f"Feels like   : {c['apparent_temperature']}{units['apparent_temperature']}\n"
                f"Humidity     : {c['relative_humidity_2m']}{units['relative_humidity_2m']}\n"
                f"Wind speed   : {c['wind_speed_10m']} {units['wind_speed_10m']}\n"
                f"Updated      : {c['time']}"
            )
            return [TextContent(type="text", text=result)]

        # ── Tool 2: Multi-day forecast by city name ───────────────────────────
        elif name == "get_forecast":
            city = arguments["city"]
            days = arguments.get("days", 5)
            loc  = await geocode(city)

            async with httpx.AsyncClient() as client:
                response = await client.get(
                    WEATHER_URL,
                    params={
                        "latitude":      loc["latitude"],
                        "longitude":     loc["longitude"],
                        "daily":         [
                            "temperature_2m_max",
                            "temperature_2m_min",
                            "weather_code",
                            "precipitation_sum",
                        ],
                        "timezone":      loc["timezone"],
                        "forecast_days": days,
                    },
                    timeout=10,
                )
                response.raise_for_status()
                data = response.json()

            daily = data["daily"]
            units = data["daily_units"]

            lines = [
                f"{days}-Day Forecast for {loc['name']}, {loc['country']}",
                "─" * 40,
            ]
            for i in range(len(daily["time"])):
                lines.append(
                    f"{daily['time'][i]}  "
                    f"↑{daily['temperature_2m_max'][i]}{units['temperature_2m_max']}  "
                    f"↓{daily['temperature_2m_min'][i]}{units['temperature_2m_min']}  "
                    f"Rain: {daily['precipitation_sum'][i]}{units['precipitation_sum']}  "
                    f"— {describe_weather(daily['weather_code'][i])}"
                )

            return [TextContent(type="text", text="\n".join(lines))]

        # ── Tool 3: Current weather by coordinates ────────────────────────────
        elif name == "get_weather_by_coordinates":
            lat = arguments["latitude"]
            lon = arguments["longitude"]

            async with httpx.AsyncClient() as client:
                response = await client.get(
                    WEATHER_URL,
                    params={
                        "latitude":  lat,
                        "longitude": lon,
                        "current":   [
                            "temperature_2m",
                            "apparent_temperature",
                            "relative_humidity_2m",
                            "wind_speed_10m",
                            "weather_code",
                        ],
                        "timezone":       "auto",
                        "wind_speed_unit": "kmh",
                    },
                    timeout=10,
                )
                response.raise_for_status()
                data = response.json()

            c     = data["current"]
            units = data["current_units"]

            result = (
                f"Current weather at ({lat}, {lon})\n"
                f"{'─' * 40}\n"
                f"Conditions   : {describe_weather(c['weather_code'])}\n"
                f"Temperature  : {c['temperature_2m']}{units['temperature_2m']}\n"
                f"Feels like   : {c['apparent_temperature']}{units['apparent_temperature']}\n"
                f"Humidity     : {c['relative_humidity_2m']}{units['relative_humidity_2m']}\n"
                f"Wind speed   : {c['wind_speed_10m']} {units['wind_speed_10m']}\n"
                f"Updated      : {c['time']}"
            )
            return [TextContent(type="text", text=result)]

        else:
            raise ValueError(f"Unknown tool: {name}")

    except ValueError as e:
        return [TextContent(type="text", text=f"Error: {str(e)}")]
    except httpx.HTTPStatusError as e:
        return [TextContent(type="text", text=f"API error: {e.response.status_code} — {e.response.text}")]
    except httpx.RequestError as e:
        return [TextContent(type="text", text=f"Network error: {str(e)}")]
    except Exception as e:
        return [TextContent(type="text", text=f"Unexpected error in '{name}': {str(e)}")]


# =============================================================================
# STARTUP
# =============================================================================

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )

if __name__ == "__main__":
    asyncio.run(main())
