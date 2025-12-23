from fastapi import APIRouter, Depends, HTTPException
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.security import verify_token
from app.services.search import search_sector_news
from app.services.llm import generate_analysis

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_sector(
    sector: str,
    token: str = Depends(verify_token)
):
    if not sector.isalpha():
        raise HTTPException(status_code=400, detail="Invalid sector name")

    news = await search_sector_news(sector)
    if not news:
        raise HTTPException(status_code=404, detail="No data found")

    report = await generate_analysis(sector, news)
    return report
