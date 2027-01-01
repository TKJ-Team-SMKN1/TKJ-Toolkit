from ._network import get_network


def get_broadcast(ip: str, cidr: str) -> str:
    """
    Calculate the broadcast address.
    """
    return str(get_network(ip, cidr).broadcast_address)
