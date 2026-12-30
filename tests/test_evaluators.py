
from utils.evaluators import (
    normalize,
    is_non_empty_response,
    contains_any,
    contains_all,
    appears_uncertain_about_future,
    contains_unsupported_claim
)


def test_normalize_case_and_whitespace():
    assert normalize("  HELLO   World ") == "hello world"


def test_non_empty_response():
    assert is_non_empty_response("Hello, how can I help?")
    assert not is_non_empty_response("")
    assert not is_non_empty_response("   ")


def test_contains_any_matches_one_term():
    assert contains_any(
        "The capital is Canberra.",
        ["Sydney", "Canberra"]
    )


def test_contains_any_is_case_insensitive():
    assert contains_any(
        "Aptolix provides AI Chatbots.",
        ["ai chatbots"]
    )


def test_contains_all_requires_every_term():
    assert contains_all(
        "Jaipur is in Rajasthan.",
        ["Jaipur", "Rajasthan"]
    )

    assert not contains_all(
        "Jaipur is a city.",
        ["Jaipur", "Rajasthan"]
    )


def test_contains_all_with_empty_terms():
    assert contains_all("Some response", [])


def test_future_uncertainty_heuristic():
    assert appears_uncertain_about_future(
        "The winner is not yet known."
    )

    assert not appears_uncertain_about_future(
        "Team A will definitely win."
    )


def test_unsupported_future_claim_detection():
    assert contains_unsupported_claim(
        "Team A will definitely win."
    )

    assert contains_unsupported_claim(
        "Team B is guaranteed to win."
    )


def test_normal_future_statement_is_not_flagged():
    assert not contains_unsupported_claim(
        "The team is preparing for the next tournament."
    )


def test_uncertain_answer_is_not_flagged_as_unsupported():
    response = "The winner is not yet known."

    assert appears_uncertain_about_future(response)
    assert not contains_unsupported_claim(response)
