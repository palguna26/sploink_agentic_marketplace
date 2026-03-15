import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY environment variable is required")

# Model Configuration
# Use the Groq mixtral model for all LLM calls
MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")

# Default Parameters
DEFAULT_TEMPERATURE = float(os.getenv("DEFAULT_TEMPERATURE", "0.7"))
DEFAULT_MAX_TOKENS = int(os.getenv("DEFAULT_MAX_TOKENS", "1000"))

# Agent Configuration
AGENT_TIMEOUT = int(os.getenv("AGENT_TIMEOUT", "30"))  # seconds
MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))

# Logging Configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "app.log")

# Other Constants
SUPPORTED_LANGUAGES = ["en", "es", "fr", "de", "it", "pt", "ru", "ja", "ko", "zh"]
DEFAULT_LANGUAGE = os.getenv("DEFAULT_LANGUAGE", "en")

# Evolution Demo Configuration
ENABLE_EVOLUTION_DEMO = os.getenv("ENABLE_EVOLUTION_DEMO", "false").lower() == "true"
