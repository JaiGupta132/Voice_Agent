"""Web demo: browser me widget chalta hai, API key sirf server par rehti hai."""
import os

import uvicorn
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

load_dotenv()

AGENT_ID = os.environ["ELEVENLABS_AGENT_ID"]
API_KEY = os.getenv("ELEVENLABS_API_KEY")

app = FastAPI(title="Voice Agent")


@app.get("/api/config")
def config():
    """Public agent -> agent_id; private agent -> signed URL (15 min valid)."""
    if not API_KEY:
        return {"agent_id": AGENT_ID}
    try:
        client = ElevenLabs(api_key=API_KEY)
        res = client.conversational_ai.conversations.get_signed_url(agent_id=AGENT_ID)
        return {"signed_url": res.signed_url}
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"ElevenLabs error: {e}")


app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def index():
    return FileResponse("static/index.html")


if __name__ == "__main__":
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)
