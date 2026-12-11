from fastapi import FastAPI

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
