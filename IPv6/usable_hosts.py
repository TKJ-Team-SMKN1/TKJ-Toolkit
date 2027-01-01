from ._network import get_network


def get_usable_hosts(ip: str, cidr: str) -> dict:
    """
    Calculate the first and last usable IPv6 host.

    IPv6 does not use broadcast addresses. For prefixes up to /126, the
    subnet-router anycast address is excluded. /127 and /128 follow the
    point-to-point and single-address rules respectively.
    """
    network = get_network(ip, cidr)
    prefix = network.prefixlen
    total = network.num_addresses

    if prefix <= 126:
        first = network.network_address + 1
        last = network[-1]
        usable = total - 1

    elif prefix == 127:
        first = network.network_address
        last = network[-1]
        usable = 2

    else:
        first = network.network_address
        last = network.network_address
        usable = 1

    return {
        "first": str(first),
        "last": str(last),
        "usable": usable,
    }
