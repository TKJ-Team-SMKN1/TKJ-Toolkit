import pytest

from IPv6.ip_addr import validate_ip


def test_valid_ip_compressed():
    assert validate_ip("2001:db8::1") == "2001:db8::1"


def test_valid_ip_expanded():
    assert validate_ip("2001:0db8:0000:0000:0000:0000:0000:0001") == "2001:db8::1"


def test_valid_ip_with_spaces():
    assert validate_ip(" 2001:db8::1 ") == "2001:db8::1"


def test_invalid_ipv4():
    with pytest.raises(ValueError):
        validate_ip("192.168.1.10")


def test_invalid_text():
    with pytest.raises(ValueError):
        validate_ip("hello")


def test_scoped_address_is_rejected():
    with pytest.raises(ValueError):
        validate_ip("fe80::1%eth0")
