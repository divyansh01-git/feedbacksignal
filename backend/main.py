from fastapi import FastAPI # type: ignore
from pydantic import BaseModel


feedback_records = []

app = FastAPI(
    title="FeedbackSignal API",
    description="AI-powered customer feedback intelligence system",
    version="0.1.0"
)

class Feedback(BaseModel):
    customer_name: str
    email: str
    message: str
    source: str


@app.get("/")
def home():
    return {
        "message": "Welcome to FeedbackSignal API",
        "status": "running"
    }

@app.post("/feedback")
def submit_feedback(feedback: Feedback):
    feedback_records.append(feedback)

    return {
        "message": "Feedback received successfully",
        "customer_name": feedback.customer_name,
        "feedback": feedback.message
    }

@app.get("/feedback")
def get_feedback():
    return {
        "total_feedback": len(feedback_records),
        "feedback_records": feedback_records
    }