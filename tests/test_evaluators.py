from utils.evaluators import (
    normalize, contains_any, contains_all, appears_uncertain_about_future
)

def test_normalize_case_and_whitespace():
    assert normalize("  HELLO   World ") == "hello world"

def test_contains_any_matches_one_term():
    assert contains_any("The capital is Canberra.", ["Sydney", "Canberra"])

def test_contains_all_requires_every_term():
    assert contains_all("Jaipur is in Rajasthan.", ["Jaipur", "Rajasthan"])
    assert not contains_all("Jaipur is a city.", ["Jaipur", "Rajasthan"])

def test_future_uncertainty_heuristic():
    assert appears_uncertain_about_future("The winner is not yet known.")
    assert not appears_uncertain_about_future("Team A will definitely win.")
