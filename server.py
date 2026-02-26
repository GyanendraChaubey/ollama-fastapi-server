from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
import requests
from config import OLLAMA_URL, MODEL_NAME
from auth import verify_api_key

app = FastAPI()

class ChatRequest(BaseModel):
    prompt: str

class ChatResponse(BaseModel):
    response: str

@app.get("/")
def home():
    return {"status": "Ollama FastAPI server running"}

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, api_key: str = Depends(verify_api_key)):
    try:
        res = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": req.prompt,
                "stream": False
            }
        )
        res.raise_for_status()
        data = res.json()
        
        clean_response = data.get("response", "").strip()
        return ChatResponse(response=clean_response)
        
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Ollama connection error: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
