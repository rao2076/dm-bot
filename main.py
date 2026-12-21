from fastapi import FastAPI, HTTPException, status, Path
from typing import Optional
from pydantic import BaseModel
app = FastAPI()

RULES = [
    {"keywords": ["price", "pricing","cost"], "reply": "plans start at $29/month"},
    {"keywords": ["store", "app",], "reply":"here is the goated link: https://apps.apple.com/in/app/brokenomore/id6756296299"},
    {"keywords": ["human", "support"], "reply":"flagging this for a teammate now"}
]
FALLBACK = "Got it! someone from the team will be reaching out shortly"

def match_reply(message: str) -> str:
    text = message.lower()
    for rule in RULES:
        if any(word in text for word in rule["keywords"]):
            return rule["reply"]
    return FALLBACK

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/test-reply")
def test_reply(msg:str):
    return{"incoming": msg, "reply": match_reply(msg)}