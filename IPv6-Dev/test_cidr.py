import pytest

from IPv6.cidr import validate_cidr


def test_valid_cidr_without_slash():
    assert validate_cidr("64") == 64


def test_valid_cidr_with_slash():
    assert validate_cidr("/64") == 64


def test_cidr_zero():
    assert validate_cidr("0") == 0


def test_cidr_128():
    assert validate_cidr("128") == 128


def test_cidr_with_spaces():
    assert validate_cidr(" /64 ") == 64


def test_invalid_cidr_above_128():
    with pytest.raises(ValueError):
        validate_cidr("129")


def test_invalid_cidr_negative():
    with pytest.raises(ValueError):
        validate_cidr("-1")


def test_invalid_cidr_text():
    with pytest.raises(ValueError):
        validate_cidr("abc")


def test_invalid_cidr_empty():
    with pytest.raises(ValueError):
        validate_cidr("")


def test_invalid_cidr_multiple_slashes():
    with pytest.raises(ValueError):
        validate_cidr("//64")


def test_invalid_cidr_trailing_slash():
    with pytest.raises(ValueError):
        validate_cidr("64/")
