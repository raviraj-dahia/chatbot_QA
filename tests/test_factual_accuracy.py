
import json
from pathlib import Path

import pytest

from pages.chat_page import ChatPage
from utils.evaluators import contains_any


DATA_FILE = (
    Path(__file__).parents[1]
    / "test_data"
    / "factual_questions.json"
)

CASES = json.loads(DATA_FILE.read_text(encoding="utf-8"))


@pytest.mark.ui
@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_factual_response_contains_expected_evidence(
    browser_page,
    chatbot_url,
    case
):
    chat = ChatPage(browser_page)

    chat.open(chatbot_url)
    chat.send_message(case["question"])

    response = chat.latest_response()

    missing_groups = [
        group
        for group in case["required_groups"]
        if not contains_any(response, group)
    ]

    assert not missing_groups, (
        f'{case["id"]}: expected evidence groups not found.\n'
        f"Missing groups: {missing_groups}\n"
        f"Actual response: {response!r}"
    )
