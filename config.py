import os

API_KEY = os.getenv("API_KEY", "mysecretkey")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL_NAME = os.getenv("MODEL_NAME", "alibayram/medgemma:4b")
