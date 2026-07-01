def build_nat(device):
    nat = device.get("nat")
    if not nat:
        return []

    cfg = []

    # NAT ACLs (for overload, etc.)
    for acl in nat.get("acls", []):
        name = acl["name"]
        for entry in acl.get("entries", []):
            seq = entry.get("seq")
            action = entry["action"]
            src = entry["source"]
            line = f"access-list {name}"
            if seq:
                line += f" {seq}"
            line += f" {action} {src}"
            cfg.append(line)

    overload = nat.get("overload")
    if overload:
        inside = overload["inside_interface"]
        outside = overload["outside_interface"]
        acl_name = overload["acl"]
        cfg.append(f"interface {inside}")
        cfg.append(" ip nat inside")
        cfg.append(f"interface {outside}")
        cfg.append(" ip nat outside")
        cfg.append(
            f"ip nat inside source list {acl_name} interface {outside} overload"
        )

    return cfg