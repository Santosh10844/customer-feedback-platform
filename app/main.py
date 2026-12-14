
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.core.database import get_db

app = FastAPI(
    title="Customer Feedback Management Platform",
    description="Backend application for managing and analyzing customer feedback using AI.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Customer Feedback Platform is running!"
    }

@app.get("/db-test")
def test_database(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))
    return {
        "database": "Connected",
        "result": result.scalar()
    }
