from fastapi import FastAPI
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse
from app.api import router

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="Trade Opportunities API",
    description="Analyzes Indian market sectors and returns trade insights",
    version="1.0"
)

app.state.limiter = limiter
app.include_router(router)

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request, exc):
    return JSONResponse(
        status_code=429,
        content={"detail": "Rate limit exceeded"}
    )
