from src.api_client import fetch_user, parse_amount


def test_fetch_user_empty_id_returns_unknown():
    # NOTE: Behavior questionable; demo to discuss in review.
    assert fetch_user("") == {"id": "", "status": "unknown"}


def test_parse_amount_parentheses_negative():
    assert parse_amount("(12.34)") == -12.34
