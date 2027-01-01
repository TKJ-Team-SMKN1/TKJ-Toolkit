from ._network import get_network


def get_usable_hosts(ip: str, cidr: str) -> dict:
    """
    Calculate the first and last usable host.

    Rules:
        /0 - /30 -> network/broadcast excluded
        /31      -> both addresses usable
        /32      -> single address
    """
    network = get_network(ip, cidr)
    prefix = network.prefixlen
    total = network.num_addresses

    if prefix <= 30:
        first = network.network_address + 1
        last = network.broadcast_address - 1
        usable = max(total - 2, 0)

    elif prefix == 31:
        first = network.network_address
        last = network.broadcast_address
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
