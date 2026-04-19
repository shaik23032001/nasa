

# server.py
import asyncio
import os
import httpx
from mcp.server.fastmcp import FastMCP

NASA_API_KEY = os.getenv("NASA_API_KEY", "DEMO_KEY")

# Create MCP Server
mcp = FastMCP("nasa-mcp-server")

# ================= NASA API Endpoints Mapping =================
NASA_ENDPOINTS = {
    "apod": "/planetary/apod",
    "neo_feed": "/neo/rest/v1/feed",
    # You can add more NASA APIs here
}

# ================= Tool: Generic NASA API Tool =================
@mcp.tool()
async def call_nasa_api(api_name: str, params: dict = None) -> dict:
    """
    Generic tool to call any NASA API using an API name.
    - api_name: Key from NASA_ENDPOINTS (like "apod" or "neo_feed")
    - params: Optional dictionary of query parameters
    """
    endpoint = NASA_ENDPOINTS.get(api_name.lower())
    if not endpoint:
        return {"error": f"Unknown API name: {api_name}. Available: {list(NASA_ENDPOINTS.keys())}"}

    url = f"https://api.nasa.gov{endpoint}"
    if params is None:
        params = {}
    params["api_key"] = NASA_API_KEY

    async with httpx.AsyncClient() as client:
        resp = await client.get(url, params=params)

    if resp.status_code != 200:
        return {"error": f"NASA API failed: {resp.text}"}

    return resp.json()

# ================= Tool: APOD Shortcut =================
@mcp.tool()
async def get_apod(date: str = None) -> dict:
    params = {}
    if date:
        params["date"] = date
    data = await call_nasa_api("apod", params)
    return {
        "title": data.get("title"),
        "date": data.get("date"),
        "explanation": data.get("explanation"),
        "url": data.get("url")
    }

# ================= Tool: NEO Feed Shortcut =================
@mcp.tool()
async def get_neo_feed(start_date: str, end_date: str) -> dict:
    params = {"start_date": start_date, "end_date": end_date}
    data = await call_nasa_api("neo_feed", params)

    neos = []
    for day, objects in data.get("near_earth_objects", {}).items():
        for obj in objects:
            neos.append({
                "name": obj.get("name"),
                "diameter_min_km": obj["estimated_diameter"]["kilometers"]["estimated_diameter_min"],
                "diameter_max_km": obj["estimated_diameter"]["kilometers"]["estimated_diameter_max"],
                "is_hazardous": obj.get("is_potentially_hazardous_asteroid")
            })
    return {"neos": neos}

# ================= Run Server =================
if __name__ == "__main__":
    asyncio.run(mcp.run())
