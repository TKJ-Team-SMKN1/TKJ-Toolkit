import ipaddress

from .cidr import validate_cidr
from .ip_addr import validate_ip


def get_network(ip: str, cidr: str) -> ipaddress.IPv6Network:
    address = validate_ip(ip)
    prefix = validate_cidr(cidr)
    return ipaddress.IPv6Network(f"{address}/{prefix}", strict=False)
