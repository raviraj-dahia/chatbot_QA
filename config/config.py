import os
from dotenv import load_dotenv
from pathlib import Path
from dataclasses import dataclass

load_dotenv()
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("CHATBOT_BASE_URL", " ").strip()
    input_selector = 'textarea[placeholder="Type your message..."]'
    send_selector = 'button:has-text("Send")'
    response_selector = 'text=If you have any other'
    timeout_ms: int = int(os.getenv("CHATBOT_TIMEOUT_MS", "15000"))

settings = Settings()
