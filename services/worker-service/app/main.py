from fastapi import FastAPI
from apscheduler.schedulers.background import BackgroundScheduler
from .tasks import send_daily_summary

app = FastAPI(title="Worker Service")

scheduler = BackgroundScheduler()
scheduler.add_job(lambda: send_daily_summary(user_id=1, token=""), "interval", minutes=60)
scheduler.start()

@app.get("/health")
def health():
    return {"status": "ok"}
