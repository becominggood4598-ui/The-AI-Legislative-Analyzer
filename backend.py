from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from groq import Groq
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(api_key="Enter your API key here")

@app.post("/api/chat")
async def chat(request: Request):
    body = await request.json()
    try:
        msg = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            max_tokens=body.get("max_tokens", 1000),
            messages=[
                {"role": "system", "content": body.get("system", "")},
                *body.get("messages", [])
            ]
        )
        return {"content": [{"type": "text", "text": msg.choices[0].message.content}]}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

app.mount("/", StaticFiles(directory=".", html=True), name="static")