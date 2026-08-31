import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # NVIDIA NIM (Kimi K3) - optional, used if PROVIDER=nvidia
    NVIDIA_API_KEY: str = os.getenv("NVIDIA_API_KEY", "")
    NVIDIA_INVOKE_URL: str = "https://integrate.api.nvidia.com/v1/chat/completions"
    NVIDIA_MODEL: str = "moonshotai/kimi-k3"

    # Groq - primary provider
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GROQ_BASE_URL: str = "https://api.groq.com/openai/v1"
    GROQ_MODEL: str = "qwen/qwen3.8-27b"

    # Active provider: "groq" (fast) or "nvidia" (Kimi K3)
    PROVIDER: str = os.getenv("PROVIDER", "groq")

    ORCHESTRATOR_INTERVAL: int = int(os.getenv("ORCHESTRATOR_INTERVAL", "60"))
    SENSOR_INTERVAL: int = int(os.getenv("SENSOR_INTERVAL", "5"))

    class Config:
        env_file = ".env"

settings = Settings()