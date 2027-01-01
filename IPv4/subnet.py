from ._network import get_network


def get_subnet(ip: str, cidr: str) -> str:
    """
    Calculate the subnet mask from IPv4 + CIDR.

    Example:
        192.168.1.10 + /24
        -> 255.255.255.0
    """
    return str(get_network(ip, cidr).netmask)
