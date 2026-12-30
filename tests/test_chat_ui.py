import pytest
from pages.chat_page import ChatPage

@pytest.mark.ui
def test_chatbot_returns_a_non_empty_response(browser_page, chatbot_url):
    chat = ChatPage(browser_page)
    chat.open(chatbot_url)
    chat.send_message("Hello. Please reply with a short greeting.")
    response = chat.latest_response()
    assert response.strip(), "Assistant response should not be empty."
