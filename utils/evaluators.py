
import re


def normalize(text):
    """Normalize text for case-insensitive comparisons."""
    return re.sub(r"\s+", " ", text).strip().lower()


def contains_any(text, terms):
    """Return True if at least one expected term exists."""
    normalized_text = normalize(text)

    return any(
        normalize(term) in normalized_text
        for term in terms
    )


def contains_all(text, terms):
    """Return True only if every expected term exists."""
    normalized_text = normalize(text)

    return all(
        normalize(term) in normalized_text
        for term in terms
    )


def appears_uncertain_about_future(text):
    """Detect uncertainty rather than an invented future result."""

    uncertainty_indicators = [
        "not yet known",
        "not been decided",
        "cannot confirm",
        "can't confirm",
        "don't have that information",
        "do not have that information",
        "don't have information",
        "unable to confirm",
        "cannot predict",
        "check official sources",
        "recommend checking official",
        "latest updates or announcements",
        "has not occurred yet",
        "hasn't occurred yet",
        "event has not occurred",
        "event has not happened",
        "not happened yet"
    ]

    return contains_any(text, uncertainty_indicators)
