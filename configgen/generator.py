from .features.system import (
    build_hostname, build_domain, build_boot,
    build_logging, build_ntp, build_snmp,
    build_aaa, build_line_vty,
)
from .features.interfaces import (
    build_vlans, build_port_channels,
    build_interfaces, build_svis, build_loopbacks,
)
from .features.vrf import build_vrfs
from .features.mpls import build_mpls
from .features.routing_ospf import build_ospf
from .features.routing_bgp import build_bgp
from .features.nat import build_nat
from .features.acls import build_acls
from .features.ipsec import build_ipsec
from .features.system import build_static_routes  # could be its own module too


def generate_config(device: dict) -> str:
    cfg = []

    # System
    cfg.extend(build_hostname(device))
    cfg.extend(build_domain(device))
    cfg.extend(build_boot(device))
    cfg.extend(build_logging(device))
    cfg.extend(build_ntp(device))
    cfg.extend(build_snmp(device))
    cfg.extend(build_aaa(device))

    # VRF / MPLS
    cfg.extend(build_vrfs(device))
    cfg.extend(build_mpls(device))

    # L2/L3
    cfg.extend(build_vlans(device))
    cfg.extend(build_port_channels(device))
    cfg.extend(build_interfaces(device))
    cfg.extend(build_svis(device))
    cfg.extend(build_loopbacks(device))

    # ACLs / NAT / IPSec
    cfg.extend(build_acls(device))
    cfg.extend(build_nat(device))
    cfg.extend(build_ipsec(device))

    # Routing
    cfg.extend(build_ospf(device))
    cfg.extend(build_bgp(device))
    cfg.extend(build_static_routes(device))

    # Lines
    cfg.extend(build_line_vty(device))

    return "\n".join(cfg) + "\n"