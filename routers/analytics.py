from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session
from models import Customer, Transaction
from database import engine, SessionLocal
from io import StringIO
import pandas as pd

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
        
@router.get("/analytics/top-spenders")
def get_top_spenders():
    query = """
        SELECT c.id as customer_id, c.name, c.email, t.amount
        FROM transactions t
        JOIN customers c ON t.customer_id = c.id
    """
    df = pd.read_sql(query, engine)

    result = (
        df.groupby(["customer_id", "name", "email"])["amount"]
        .sum()
        .reset_index()
        .sort_values(by="amount", ascending=False)
        .head(2)
    )

    return result.to_dict(orient="records")

@router.get("/analytics/download-report")
def download_csv_report(db: Session = Depends(get_db)):
    # Fetch joined customer + transaction data
    data = (
        db.query(
            Customer.id.label("Customer ID"),
            Customer.name.label("Name"),
            Customer.email.label("Email"),
            Transaction.amount.label("Transaction Amount"),
            Transaction.timestamp.label("Timestamp")
        )
        .join(Transaction, Customer.id == Transaction.customer_id)
        .all()
    )

    records = [row._asdict() for row in data]

    df = pd.DataFrame(records)

    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)
    csv_content = csv_buffer.getvalue()

    return Response(
        content=csv_content,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=report.csv"}
    )