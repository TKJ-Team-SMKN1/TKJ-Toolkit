from ._network import get_network


def get_network_address(ip: str, cidr: str) -> str:
    """
    Calculate the IPv6 network address.
    """
    return str(get_network(ip, cidr).network_address)
