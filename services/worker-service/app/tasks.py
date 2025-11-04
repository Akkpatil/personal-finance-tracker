import requests, os
from dotenv import load_dotenv
load_dotenv()

AI_URL = os.getenv("AI_SERVICE_URL", "http://ai-service:8003")
TX_URL = os.getenv("TRANSACTIONS_SERVICE_URL", "http://transactions-service:8002")

def send_daily_summary(user_id, token):
    # In a real setup we'd fetch aggregated data, then call AI for summary, then send email/push
    payload = {"user_id": user_id, "timeframe_days": 1}
    try:
        r = requests.post(f"{AI_URL}/insights", json=payload, timeout=10)
        summary = r.json().get("summary")
        print(f"[worker] Daily summary for {user_id}: {summary[:120]}")
    except Exception as e:
        print("AI call failed", e)
