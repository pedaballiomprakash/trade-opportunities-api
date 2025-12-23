import httpx

async def search_sector_news(sector: str):
    query = f"{sector} sector India market news"
    url = f"https://duckduckgo.com/?q={query}&t=h_&ia=news"

    async with httpx.AsyncClient(timeout=10) as client:
        try:
            response = await client.get(url)
            if response.status_code == 200:
                return response.text[:2000]  # simulate extracted data
        except Exception:
            return None
