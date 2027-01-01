import ipaddress


def validate_ip(ip: str) -> str:
    """
    Validate an IPv6 address and return its normalized representation.

    Raises:
        ValueError: If the IP address is invalid.
    """
    try:
        value = ip.strip()
        if "%" in value:
            raise ValueError("Scoped IPv6 addresses are not supported")
        address = ipaddress.IPv6Address(value)
        return str(address)
    except (AttributeError, ValueError) as exc:
        raise ValueError("Invalid IPv6 address") from exc
