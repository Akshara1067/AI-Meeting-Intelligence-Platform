import asyncio
import json
import uuid
from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="AI Meeting Assistant API (Mock Mode)")

# Enable CORS for frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for simulated bot states
bot_db = {}


class StartBotRequest(BaseModel):
    room_url: str


# --- ROUTE 0: Health Check ---
@app.get("/")
async def root():
    return {
        "status": "online",
        "mode": "mock",
        "message": "AI Meeting Assistant Mock Backend is active. No API keys required!"
    }


# --- ROUTE 1: Create Simulated Meeting Room ---
@app.post("/api/create-room")
async def create_room():
    # Returns a public Daily demo room URL so WebRTC video loading works immediately
    return {"url": "https://demo.daily.co/hello"}


# --- ROUTE 2: Deploy Simulated AI Assistant ---
@app.post("/api/start-recording")
async def start_recording(request: StartBotRequest, background_tasks: BackgroundTasks):
    bot_id = f"mock-bot-{uuid.uuid4().hex[:8]}"

    # Initialize bot state in memory
    bot_db[bot_id] = {
        "status": "recording",
        "mom": None
    }

    # Queue background processing simulation
    background_tasks.add_task(simulate_ai_pipeline, bot_id)

    return {"status": "bot_deployed", "bot_id": bot_id}


# --- ROUTE 3: Stop / Eject AI Assistant ---
@app.post("/api/stop-recording/{bot_id}")
async def stop_recording(bot_id: str):
    if bot_id in bot_db:
        bot_db[bot_id]["status"] = "processing_ai"
        return {"status": "bot_leaving", "bot_id": bot_id}
    raise HTTPException(status_code=404, detail="Bot ID not found")


# --- ROUTE 4: Poll Summary Status ---
@app.get("/api/meeting-summary/{bot_id}")
async def get_meeting_summary(bot_id: str):
    if bot_id not in bot_db:
        raise HTTPException(status_code=404, detail="Bot ID not found")
    
    return bot_db[bot_id]


# --- BACKGROUND SIMULATOR PIPELINE ---
async def simulate_ai_pipeline(bot_id: str):
    """
    Simulates real-world lifecycle:
    1. Recording state (10s)
    2. Processing AI state (3s)
    3. Generating final structured Minutes of Meeting (MoM)
    """
    await asyncio.sleep(10)  # Simulate 10 seconds of active recording

    if bot_id in bot_db and bot_db[bot_id]["status"] == "recording":
        bot_db[bot_id]["status"] = "processing_ai"
        await asyncio.sleep(3)  # Simulate Deepgram + OpenAI processing delay

        # Generate realistic sample MoM JSON output
        mock_mom = {
            "summary": "The engineering team reviewed the Q3 AI Meeting Assistant product roadmap. Key priorities include finalizing the async FastAPI architecture, implementing PDF export options, and polishing the glassmorphic dark-mode UI for developer demos.",
            "topics": [
                {
                    "title": "Backend Architecture & Mock Pipeline",
                    "discussion": "Discussed implementing async FastAPI endpoints to decouple bot deployment from transcription tasks.",
                    "decisions": "Approved the mock pipeline approach for zero-cost client demonstrations."
                },
                {
                    "title": "Frontend UI & Export Capabilities",
                    "discussion": "Reviewed the Tailwind CSS glassmorphism layout, WebRTC frame integration, and client-side PDF rendering using html2pdf.js.",
                    "decisions": "Validated full Markdown copy and PDF download functionality."
                }
            ],
            "action_items": [
                {
                    "task": "Finalize GitHub repository documentation and architecture diagram",
                    "assignee": "Lead Engineer",
                    "priority": "High"
                },
                {
                    "task": "Record 60-second video demo for portfolio showcase",
                    "assignee": "Frontend Developer",
                    "priority": "Medium"
                }
            ]
        }

        bot_db[bot_id]["mom"] = json.dumps(mock_mom)
        bot_db[bot_id]["status"] = "completed"
