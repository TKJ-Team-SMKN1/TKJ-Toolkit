import pytest

from IPv6.network_addr import get_network_address


def test_network_address_64():
    assert get_network_address("2001:db8::1234", "/64") == "2001:db8::"


def test_network_address_32_without_slash():
    assert get_network_address("2001:db8:1::1", "32") == "2001:db8::"


def test_network_address_128():
    assert get_network_address("2001:db8::1", "/128") == "2001:db8::1"


def test_invalid_ip():
    with pytest.raises(ValueError):
        get_network_address("192.168.1.10", "/64")


def test_invalid_cidr():
    with pytest.raises(ValueError):
        get_network_address("2001:db8::1", "/129")
