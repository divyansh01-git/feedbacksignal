from fastapi import FastAPI # type: ignore

app = FastAPI(
    title="FeedbackSignal API",
    description="AI-powered customer feedback intelligence system",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to FeedbackSignal API",
        "status": "running"
    }