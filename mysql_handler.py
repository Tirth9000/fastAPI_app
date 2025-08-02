from sqlalchemy.orm import Session
from models import Customer, Transaction 
from datetime import datetime

def get_all_customers(db: Session):
    return db.query(Customer).all()

def get_customer_transactions(db: Session, customer_id: int):
    return db.query(Transaction).filter(Transaction.customer_id == customer_id).all()

def insert_transaction(db: Session, customer_id: int, amount: float):
    transaction = Transaction(
        customer_id=customer_id,
        amount=amount,
        timestamp=datetime.utcnow()
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return {"message": "Transaction inserted successfully", "transaction_id": transaction.id}