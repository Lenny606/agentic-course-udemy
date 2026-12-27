from fastapi import FastAPI
from dotenv import load_dotenv
import os

# Load environment variables if .env exists
load_dotenv(override=True)

app = FastAPI(title="Agentic Course API")

@app.get("/")
def read_root():
    return {
        "message": "Hello from Uvicorn server running in WSL!",
        "status": "success",
        "api_key_loaded": os.getenv("OPENAI_API_KEY") is not None
    }
