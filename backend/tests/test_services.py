import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from services import is_valid_transition, hash_password, verify_password


def test_requested_to_accepted():
    assert is_valid_transition("requested", "accepted") is True


def test_accepted_to_completed():
    assert is_valid_transition("accepted", "completed") is True


def test_completed_to_accepted():
    assert is_valid_transition("completed", "accepted") is False


def test_cancelled_to_requested():
    assert is_valid_transition("cancelled", "requested") is False

def test_requested_to_cancelled():
    assert is_valid_transition("requested", "cancelled") is True

def test_accepted_to_cancelled():
    assert is_valid_transition("accepted", "cancelled") is False

def test_verify_correct_password():
    hashed = hash_password("Test@12345")

    assert verify_password("Test@12345", hashed) is True


def test_verify_wrong_password():
    hashed = hash_password("Test@12345")

    assert verify_password("WrongPassword", hashed) is False