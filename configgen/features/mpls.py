def build_mpls(device):
    mpls = device.get("mpls")
    if not mpls:
        return []

    cfg = ["mpls ip"]
    ldp = mpls.get("ldp")
    if ldp and ldp.get("enabled"):
        cfg.append("mpls label protocol ldp")
        if "router_id" in ldp:
            cfg.append(f"mpls ldp router-id {ldp['router_id']} force")
        for iface in ldp.get("interfaces", []):
            cfg.append(f"interface {iface}")
            cfg.append(" mpls ip")
    return cfg