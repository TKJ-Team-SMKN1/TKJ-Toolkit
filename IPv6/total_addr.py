from ._network import get_network


def get_total_addresses(ip: str, cidr: str) -> int:
    """
    Calculate the total number of IPv6 addresses in the network.
    """
    return get_network(ip, cidr).num_addresses
