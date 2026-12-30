
import pytest
from playwright.sync_api import expect

from pages.chat_page import ChatPage


@pytest.mark.ui
def test_chat_input_is_available_without_submitting_empty_message(
    browser_page,
    chatbot_url
):
    chat = ChatPage(browser_page)

    chat.open(chatbot_url)

    # Wait for the chatbot input to become visible.
    expect(chat.message_input).to_be_visible(timeout=15000)

    # Verify the input is enabled.
    expect(chat.message_input).to_be_enabled()
