import os

class Config:
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")
    OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
    DEFAULT_TEMPLATE = "standard"
