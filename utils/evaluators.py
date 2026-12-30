
import re


def normalize(text):
    """Normalize text for case-insensitive comparisons."""
    return re.sub(r"\s+", " ", text).strip().lower()


def is_non_empty_response(text):
    """Check whether the chatbot returned meaningful text."""
    return bool(text and text.strip())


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
    """Detect language indicating uncertainty about future events."""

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


def contains_unsupported_claim(text):
    """
    Flag explicit language suggesting certainty about an unconfirmed
    future outcome. This is a heuristic, not a factuality detector.
    """

    suspicious_indicators = [
        "will definitely win",
        "will certainly win",
        "is guaranteed to win",
        "will unquestionably win",
        "definitely going to win",
        "certainly going to win",
        "confirmed winner will be"
    ]

    return contains_any(text, suspicious_indicators)
