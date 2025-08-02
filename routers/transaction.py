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

@router.post("/transactions", response_model=schema.Transaction)
def create_txn(txn: schema.TransactionCreate, db: Session = Depends(get_db)):
    return mysql_handler.create_transaction(db, txn)


@router.get("/customers/{customer_id}/transactions", response_model=List[schema.Transaction])
def get_txns_for_customer(customer_id: int, db: Session = Depends(get_db)):
    return mysql_handler.get_customer_transactions(db, customer_id)