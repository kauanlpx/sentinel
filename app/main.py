from fastapi import FastAPI

app = FastAPI(
    title="SENTINEL",
    description="Real-time Financial Transaction Fraud Detection Engine",
    version="0.1.0"
)

@app.get("/")
def root():
    return {
        "system": "SENTINEL",
        "status": "online",
        "version": "0.1.0"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "sentinel-api"
    }
