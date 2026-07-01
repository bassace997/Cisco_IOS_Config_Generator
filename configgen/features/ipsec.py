def build_ipsec(device):
    ipsec = device.get("ipsec")
    if not ipsec:
        return []

    cfg = []

    # ISAKMP policies
    for pol in ipsec.get("isakmp_policies", []):
        cfg.append(f"crypto isakmp policy {pol['number']}")
        cfg.append(f" encr {pol['encryption']}")
        cfg.append(f" hash {pol['hash']}")
        cfg.append(f" authentication {pol['authentication']}")
        cfg.append(f" group {pol['group']}")
        cfg.append(f" lifetime {pol['lifetime']}")

    # Pre-shared keys
    for key in ipsec.get("pre_shared_keys", []):
        cfg.append(f"crypto isakmp key {key['key']} address {key['peer']}")

    # Transform sets
    for ts in ipsec.get("transform_sets", []):
        cfg.append(f"crypto ipsec transform-set {ts['name']} {ts['transform']}")

    # VPN ACLs
    for acl in ipsec.get("vpn_acls", []):
        name = acl["name"]
        for entry in acl.get("entries", []):
            seq = entry.get("seq")
            action = entry["action"]
            proto = entry.get("protocol", "ip")
            src = entry["source"]
            dst = entry["destination"]
            line = f"access-list {name}"
            if seq:
                line += f" {seq}"
            line += f" {action} {proto} {src} {dst}"
            cfg.append(line)

    # Crypto maps
    for cmap in ipsec.get("crypto_maps", []):
        cfg.append(
            f"crypto map {cmap['name']} {cmap['seq']} ipsec-isakmp"
        )
        cfg.append(f" set peer {cmap['peer']}")
        cfg.append(f" set transform-set {cmap['transform_set']}")
        cfg.append(f" match address {cmap['acl']}")
        if "pfs_group" in cmap:
            cfg.append(f" set pfs group{cmap['pfs_group']}")
        if "lifetime" in cmap:
            cfg.append(f" set security-association lifetime seconds {cmap['lifetime']}")
        if "outbound_interface" in cmap:
            cfg.append(f"interface {cmap['outbound_interface']}")
            cfg.append(f" crypto map {cmap['name']}")

    return cfg