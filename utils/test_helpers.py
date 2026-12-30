from datetime import datetime
from pathlib import Path

def save_screenshot(page, name: str) -> str:
    folder = Path("screenshots")
    folder.mkdir(exist_ok=True)
    safe_name = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in name)
    path = folder / f"{safe_name}_{datetime.now():%Y%m%d_%H%M%S}.png"
    page.screenshot(path=str(path), full_page=True)
    return str(path)
