def validate_cidr(cidr: str) -> int:
    """
    Validate an IPv6 CIDR prefix from 0 to 128.

    Accepts values with or without a leading slash.

    Raises:
        ValueError: If the CIDR is invalid.
    """
    value = str(cidr).strip()

    if value.startswith("/"):
        value = value[1:]

    if "/" in value:
        raise ValueError("Invalid CIDR format")

    if not value.isdigit():
        raise ValueError("CIDR must be a number from 0 to 128")

    prefix = int(value)

    if not 0 <= prefix <= 128:
        raise ValueError("CIDR must be between 0 and 128")

    return prefix
