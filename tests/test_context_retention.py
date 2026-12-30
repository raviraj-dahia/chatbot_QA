import pytest
from pages.chat_page import ChatPage
from utils.evaluators import contains_any

@pytest.mark.ui
def test_context_is_retained_for_follow_up(browser_page, chatbot_url):
    chat = ChatPage(browser_page)
    chat.open(chatbot_url)
    chat.send_message("For this conversation, remember that my planned destination is Jaipur.")
    chat.latest_response()
    chat.send_message("Which destination did I mention?")
    response = chat.latest_response()
    assert contains_any(response, ["Jaipur"]), f"Context not found: {response!r}"
