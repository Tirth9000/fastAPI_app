from fastapi import FastAPI
import models
from database import engine
from routers import customer, transaction, analytics

models.base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(customer.router)
app.include_router(transaction.router)
app.include_router(analytics.router)

@app.get("/")
def home():
    return {"message": "FastAPI with MySQL and CRUD is ready!"}