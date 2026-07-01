import ipaddress

def build_ospf(device):
    ospf = device.get("ospf")
    if not ospf:
        return []

    cfg = [f"router ospf {ospf['process_id']}"]

    if "router_id" in ospf:
        cfg.append(f" router-id {ospf['router_id']}")

    area = ospf.get("area", 0)
    for net in ospf.get("networks", []):
        network = ipaddress.ip_network(net, strict=False)
        cfg.append(
            f" network {network.network_address} {network.hostmask} area {area}"
        )

    for p in ospf.get("passive_interfaces", []):
        cfg.append(f" passive-interface {p}")

    return cfg