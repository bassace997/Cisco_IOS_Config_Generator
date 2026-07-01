def build_bgp(device):
    bgp = device.get("bgp")
    if not bgp:
        return []

    cfg = [f"router bgp {bgp['asn']}"]

    if "router_id" in bgp:
        cfg.append(f" bgp router-id {bgp['router_id']}")

    # Global AFs
    for af_name, af_data in bgp.get("address_families", {}).items():
        cfg.append(f" address-family {af_name}")
        if af_name == "ipv4":
            for vrf_af in af_data.get("vrfs", []):
                # This is for vpnv4/vrf AF under BGP VRF contexts if needed later
                pass
        cfg.append(" exit-address-family")

    # VPNv4 neighbors
    for af_name, af_data in bgp.get("address_families", {}).items():
        if af_name == "vpnv4":
            cfg.append(" address-family vpnv4")
            for nbr in af_data.get("neighbors", []):
                cfg.append(f"  neighbor {nbr} activate")
            cfg.append(" exit-address-family")

    # Neighbors base
    for nbr in bgp.get("neighbors", []):
        ip = nbr["ip"]
        cfg.append(f" neighbor {ip} remote-as {nbr['remote_as']}")
        if "description" in nbr:
            cfg.append(f" neighbor {ip} description {nbr['description']}")
        if "update_source" in nbr:
            cfg.append(f" neighbor {ip} update-source {nbr['update_source']}")
        if nbr.get("next_hop_self", False):
            cfg.append(f" neighbor {ip} next-hop-self")
        if nbr.get("address_family_ipv4_vpnv4"):
            cfg.append(" address-family vpnv4")
            cfg.append(f"  neighbor {ip} activate")
            cfg.append(" exit-address-family")

    # Simple IPv4 networks
    for net in bgp.get("networks", []):
        cfg.append(f" network {net}")

    return cfg