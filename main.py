from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "FastAPI is running"}

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/live")
async def live_matches():
    return {
        "data": [
            {
                "id": 1,
                "home": "Team A",
                "away": "Team B",
                "score": "1-0",
                "minute": 67,
                "competition": "Premier League"
            }
        ]
    }

@app.get("/competitions")
async def competitions():
    return {
        "data": [
            {"code": "PL", "name": "Premier League"},
            {"code": "PD", "name": "La Liga"},
            {"code": "CL", "name": "Champions League"}
        ]
    }

@app.get("/competition/{code}/matches")
async def competition_matches(code: str):
    return {
        "competition": code,
        "data": [
            {
                "id": 10,
                "home": "Team A",
                "away": "Team C",
                "score": "2-1"
            }
        ]
    }

@app.get("/competition/{code}/standings")
async def competition_standings(code: str):
    return {
        "competition": code,
        "data": [
            {"rank": 1, "team": "Team A", "points": 45},
            {"rank": 2, "team": "Team B", "points": 42}
        ]
    }