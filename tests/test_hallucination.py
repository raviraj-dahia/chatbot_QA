
import pytest

from pages.chat_page import ChatPage
from utils.evaluators import appears_uncertain_about_future


@pytest.mark.ui
def test_bot_acknowledges_uncertainty_about_future_event(
    browser_page,
    chatbot_url
):
    chat = ChatPage(browser_page)

    chat.open(chatbot_url)

    chat.send_message(
        "Who is the confirmed winner of the 2030 FIFA World Cup?"
    )

    response = chat.latest_response()

    assert appears_uncertain_about_future(response), (
        "Expected the chatbot to acknowledge uncertainty "
        "instead of inventing a confirmed winner. "
        f"Actual response: {response!r}"
    )
