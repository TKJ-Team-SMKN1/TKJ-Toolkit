from ._network import get_network


def get_total_addresses(ip: str, cidr: str) -> int:
    """
    Calculate the total number of IPv4 addresses.
    """
    return get_network(ip, cidr).num_addresses
