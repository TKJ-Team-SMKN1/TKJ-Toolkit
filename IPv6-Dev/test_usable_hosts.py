import pytest

from IPv6.usable_hosts import get_usable_hosts


def test_usable_hosts_64():
    result = get_usable_hosts("2001:db8::1234", "/64")

    assert result["first"] == "2001:db8::1"
    assert result["last"] == "2001:db8::ffff:ffff:ffff:ffff"
    assert result["usable"] == 2**64 - 1


def test_usable_hosts_126():
    result = get_usable_hosts("2001:db8::5", "/126")

    assert result["first"] == "2001:db8::5"
    assert result["last"] == "2001:db8::7"
    assert result["usable"] == 3


def test_usable_hosts_127():
    result = get_usable_hosts("2001:db8::1", "/127")

    assert result["first"] == "2001:db8::"
    assert result["last"] == "2001:db8::1"
    assert result["usable"] == 2


def test_usable_hosts_128():
    result = get_usable_hosts("2001:db8::1", "/128")

    assert result["first"] == "2001:db8::1"
    assert result["last"] == "2001:db8::1"
    assert result["usable"] == 1


def test_invalid_ip():
    with pytest.raises(ValueError):
        get_usable_hosts("999.999.999.999", "/64")


def test_invalid_cidr():
    with pytest.raises(ValueError):
        get_usable_hosts("2001:db8::1", "/129")
