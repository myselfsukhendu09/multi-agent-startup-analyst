import os
from dotenv import load_dotenv

load_dotenv()

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "simulated")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.3"))
MEMORY_DIR = os.getenv("MEMORY_DIR", "./memory")
HUMAN_APPROVAL_ENABLED = os.getenv("HUMAN_APPROVAL_ENABLED", "true").lower() == "true"

PORT = int(os.getenv("PORT", "8000"))
