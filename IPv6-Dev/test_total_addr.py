import pytest

from IPv6.total_addr import get_total_addresses


def test_total_addresses_64():
    assert get_total_addresses("2001:db8::1", "/64") == 2**64


def test_total_addresses_32():
    assert get_total_addresses("2001:db8::1", "/32") == 2**96


def test_total_addresses_127():
    assert get_total_addresses("2001:db8::1", "/127") == 2


def test_total_addresses_128():
    assert get_total_addresses("2001:db8::1", "/128") == 1


def test_invalid_ip():
    with pytest.raises(ValueError):
        get_total_addresses("not-an-ip", "/64")


def test_invalid_cidr():
    with pytest.raises(ValueError):
        get_total_addresses("2001:db8::1", "-1")
