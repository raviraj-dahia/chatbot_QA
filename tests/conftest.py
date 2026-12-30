import pytest
from playwright.sync_api import sync_playwright
from config.config import settings
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

@pytest.fixture
def browser_page():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.set_default_timeout(settings.timeout_ms)
        yield page
        browser.close()

@pytest.fixture
def chatbot_url():
    if not settings.base_url:
        pytest.skip("Set CHATBOT_BASE_URL for an authorized chatbot test environment.")
    return settings.base_url
