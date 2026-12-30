import pytest
from pages.chat_page import ChatPage

@pytest.mark.ui
def test_new_chat_control_is_visible_when_selector_exists(browser_page, chatbot_url):
    chat = ChatPage(browser_page)
    chat.open(chatbot_url)
    new_chat = browser_page.locator('[data-testid="new-chat"]')
    if new_chat.count() == 0:
        pytest.skip("AUT does not expose the default new-chat test selector.")
    assert new_chat.first.is_visible()
