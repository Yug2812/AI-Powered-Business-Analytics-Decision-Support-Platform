from fastapi import FastAPI

app = FastAPI(
    title="AI Business Analytics API",
    description="API for business analytics and decision support.",
    version="0.1.0"
)

@app.get("/")
def root():
    return {
        "message": "AI Business Analytics API",
        "status": "under development"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}
