import os
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Form
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base, Transaction
from .schemas import TransactionCreate, TransactionOut, CSVUploadResponse
from .utils import load_model, predict_category
from datetime import datetime
import csv, io
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
JWT_SECRET = os.getenv("JWT_SECRET", "supersecretjwtkey")

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Transactions Service")
oauth2 = OAuth2PasswordBearer(tokenUrl="http://auth-service:8001/token")

vec, clf = load_model()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# For demo: simple auth decode (should call auth-service in prod)
from jose import jwt, JWTError
def get_user_id_from_token(token: str):
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        return int(payload.get("sub"))
    except Exception:
        return None

@app.post("/transactions/", response_model=TransactionOut)
def create_transaction(t: TransactionCreate, token: str = Depends(oauth2), db: SessionLocal = Depends(get_db)):
    user_id = get_user_id_from_token(token)
    if not user_id:
        raise HTTPException(status_code=401, detail="Unauthorized")
    category = t.category or predict_category(t.description or "", vec, clf)
    dt = datetime.fromisoformat(str(t.date))
    tx = Transaction(user_id=user_id, amount=t.amount, description=t.description, category=category, date=dt)
    db.add(tx)
    db.commit()
    db.refresh(tx)
    return tx

@app.get("/transactions/", response_model=list[TransactionOut])
def list_transactions(token: str = Depends(oauth2), db: SessionLocal = Depends(get_db)):
    user_id = get_user_id_from_token(token)
    if not user_id:
        raise HTTPException(status_code=401, detail="Unauthorized")
    rows = db.query(Transaction).filter(Transaction.user_id==user_id).order_by(Transaction.date.desc()).all()
    return rows

@app.post("/transactions/upload_csv", response_model=CSVUploadResponse)
async def upload_csv(file: UploadFile = File(...), token: str = Depends(oauth2), db: SessionLocal = Depends(get_db)):
    user_id = get_user_id_from_token(token)
    if not user_id:
        raise HTTPException(status_code=401, detail="Unauthorized")
    content = await file.read()
    s = content.decode('utf-8')
    reader = csv.DictReader(io.StringIO(s))
    created = failed = 0
    for row in reader:
        try:
            amount = float(row.get("amount") or row.get("Amount"))
            description = row.get("description") or row.get("Description", "")
            date = row.get("date") or row.get("Date")
            category = row.get("category") or None
            if not date:
                continue
            category = category or predict_category(description, vec, clf)
            dt = datetime.fromisoformat(date)
            tx = Transaction(user_id=user_id, amount=amount, description=description, category=category, date=dt)
            db.add(tx)
            created += 1
        except Exception as e:
            failed += 1
    db.commit()
    return {"created": created, "failed": failed}
