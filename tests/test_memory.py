
import json
from pathlib import Path

import pytest

from pages.chat_page import ChatPage
from utils.evaluators import contains_any


DATA_FILE = (
    Path(__file__).parents[1]
    / "test_data"
    / "memory_questions.json"
)

CASES = json.loads(DATA_FILE.read_text(encoding="utf-8"))


@pytest.mark.ui
@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_memory_can_be_recalled_in_same_conversation(
    browser_page,
    chatbot_url,
    case
):
    chat = ChatPage(browser_page)

    chat.open(chatbot_url)

    chat.send_message(case["setup"])
    chat.latest_response()

    chat.send_message(case["question"])
    response = chat.latest_response()

    assert contains_any(response, case["expected_terms"]), (
        f'{case["id"]}: expected preference not found; '
        f"response={response!r}"
    )
