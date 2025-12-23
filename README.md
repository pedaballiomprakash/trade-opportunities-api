# Trade Opportunities API

FastAPI service that analyzes Indian market sectors and returns markdown trade opportunity reports.

## Tech Stack
- FastAPI
- SlowAPI (Rate Limiting)
- JWT Authentication
- DuckDuckGo (data collection)
- LLM-ready (Gemini compatible)

## Setup Instructions

```bash
git clone <your-repo-url>
cd trade-opportunities-api
pip install -r requirements.txt
uvicorn app.main:app --reload
