from pydantic import BaseModel
from datetime import date
from typing import Optional, List

class TransactionCreate(BaseModel):
    amount: float
    description: Optional[str] = None
    date: date
    category: Optional[str] = None

class TransactionOut(TransactionCreate):
    id: int
    user_id: int
    class Config:
        orm_mode = True

class CSVUploadResponse(BaseModel):
    created: int
    failed: int
