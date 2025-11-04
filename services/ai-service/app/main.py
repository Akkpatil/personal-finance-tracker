from fastapi import FastAPI, HTTPException, Depends
from .gemini_client import ask_gemini
from .schemas import InsightRequest, InsightResponse, SimulationRequest
import os
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(title="AI Insights Service")

@app.post("/insights", response_model=InsightResponse)
def insights(req: InsightRequest):
    # Build prompt - in production gather transactions from transactions-service
    prompt = f"Generate a concise monthly finance summary for user {req.user_id} covering the last {req.timeframe_days} days. Provide main spend categories, suggestions to save, and 3 quick actions."
    try:
        resp = ask_gemini(prompt)
        text = resp.get("text", "") if isinstance(resp, dict) else str(resp)
        return {"summary": text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/simulate")
def simulate(req: SimulationRequest):
    # For demo, just return a mocked response
    prompt = f"Simulate effect of scenario for user {req.user_id}: {req.scenario}. Provide projected monthly savings and categories impacted."
    try:
        resp = ask_gemini(prompt)
        text = resp.get("text", "") if isinstance(resp, dict) else str(resp)
        return {"result": text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/badges")
def badges(user_id: int):
    # Return a sample gamification payload
    return {"badges": [{"id": "onfire", "name": "On Fire", "desc": "Saved 20% this month"}], "streak": 3}
