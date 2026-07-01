def build_acls(device):
    acls = device.get("acls", [])
    cfg = []
    for acl in acls:
        name = acl["name"]
        acl_type = acl.get("type", "standard")
        for entry in acl.get("entries", []):
            seq = entry.get("seq")
            action = entry["action"]
            if acl_type == "standard":
                src = entry["source"]
                line = f"access-list {name} {action} {src}"
                if seq:
                    line = f"access-list {name} {seq} {action} {src}"
                cfg.append(line)
            else:  # extended
                proto = entry.get("protocol", "ip")
                src = entry.get("source", "any")
                dst = entry.get("destination", "any")
                dport = entry.get("dport")
                line = f"access-list {name}"
                if seq:
                    line += f" {seq}"
                line += f" {action} {proto} {src} {dst}"
                if dport:
                    line += f" eq {dport}"
                cfg.append(line)

    return cfg