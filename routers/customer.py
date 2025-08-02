from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.orm import Session
import mysql_handler, schema
from database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/customers", response_model=List[schema.Customer])
def get_all_customers(db: Session = Depends(get_db)):
    return mysql_handler.get_all_customers(db)