import ipaddress

def _cidr_to_mask(cidr: str) -> str:
    ip, mask = cidr.split("/")
    net = ipaddress.ip_network(f"0.0.0.0/{mask}")
    return ip, str(net.netmask)


def build_vlans(device):
    vlans = device.get("vlans", [])
    cfg = []
    for vlan in vlans:
        cfg.append(f"vlan {vlan['id']}")
        if "name" in vlan:
            cfg.append(f" name {vlan['name']}")
    return cfg


def build_port_channels(device):
    pcs = device.get("port_channels", [])
    cfg = []
    for pc in pcs:
        name = pc["name"]
        cfg.append(f"interface {name}")
        mode = pc.get("mode")
        if mode:
            cfg.append(f" channel-group mode {mode}")
        for member in pc.get("members", []):
            cfg.append(f"interface {member}")
            cfg.append(f" channel-group {name.lstrip('Port-channel')} mode {mode}")
    return cfg


def build_interfaces(device):
    interfaces = device.get("interfaces", [])
    cfg = []
    for iface in interfaces:
        cfg.append(f"interface {iface['name']}")

        if "description" in iface:
            cfg.append(f" description {iface['description']}")

        if "ip_address" in iface:
            ip, mask = _cidr_to_mask(iface["ip_address"])
            cfg.append(f" ip address {ip} {mask}")

        # VRF
        if "vrf" in iface:
            cfg.append(f" ip vrf forwarding {iface['vrf']}")

        # Switchport
        sw = iface.get("switchport")
        if sw:
            cfg.append(" switchport")
            if sw.get("mode") == "access":
                cfg.append(" switchport mode access")
                if "access_vlan" in sw:
                    cfg.append(f" switchport access vlan {sw['access_vlan']}")
            elif sw.get("mode") == "trunk":
                cfg.append(" switchport mode trunk")
                if "trunk_allowed_vlans" in sw:
                    vlans = ",".join(map(str, sw["trunk_allowed_vlans"]))
                    cfg.append(f" switchport trunk allowed vlan {vlans}")

        # MPLS
        if iface.get("mpls", {}).get("enabled"):
            cfg.append(" mpls ip")

        # Shutdown
        if iface.get("shutdown", False):
            cfg.append(" shutdown")
        else:
            cfg.append(" no shutdown")

    return cfg


def build_svis(device):
    svis = device.get("svi_interfaces", [])
    cfg = []
    for svi in svis:
        vlan = svi["vlan"]
        cfg.append(f"interface Vlan{vlan}")

        if "description" in svi:
            cfg.append(f" description {svi['description']}")

        if "ip_address" in svi:
            ip, mask = _cidr_to_mask(svi["ip_address"])
            cfg.append(f" ip address {ip} {mask}")

        if "vrf" in svi:
            cfg.append(f" ip vrf forwarding {svi['vrf']}")

        if svi.get("shutdown", False):
            cfg.append(" shutdown")
        else:
            cfg.append(" no shutdown")

    return cfg


def build_loopbacks(device):
    lbs = device.get("loopbacks", [])
    cfg = []
    for lo in lbs:
        cfg.append(f"interface {lo['name']}")
        ip, mask = _cidr_to_mask(lo["ip_address"])
        if "vrf" in lo:
            cfg.append(f" ip vrf forwarding {lo['vrf']}")
        cfg.append(f" ip address {ip} {mask}")
        cfg.append(" no shutdown")
    return cfg