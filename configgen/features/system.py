import ipaddress

def build_hostname(device):
    if "hostname" in device:
        return [f"hostname {device['hostname']}"]
    return []


def build_domain(device):
    if "domain_name" in device:
        return [f"ip domain-name {device['domain_name']}"]
    return []


def build_boot(device):
    if "boot_config" in device:
        return [
            "no service config",
            "no boot network",
            f"boot config {device['boot_config']}",
        ]
    return []


def build_logging(device):
    logging = device.get("logging")
    if not logging:
        return []
    cfg = ["logging on"]
    if "buffered" in logging:
        cfg.append(f"logging buffered {logging['buffered']}")
    for host in logging.get("hosts", []):
        cfg.append(f"logging host {host}")
    return cfg


def build_ntp(device):
    ntp = device.get("ntp")
    if not ntp:
        return []
    cfg = []
    for server in ntp.get("servers", []):
        cfg.append(f"ntp server {server}")
    return cfg


def build_snmp(device):
    snmp = device.get("snmp")
    if not snmp:
        return []
    cfg = []
    for comm in snmp.get("communities", []):
        mode = "ro" if comm.get("ro", True) else "rw"
        cfg.append(f"snmp-server community {comm['name']} {mode}")
    return cfg


def build_aaa(device):
    aaa = device.get("aaa")
    if not aaa:
        return []
    cfg = []
    if aaa.get("new_model", False):
        cfg.append("aaa new-model")
    auth = aaa.get("authentication", {})
    if "login_default" in auth:
        cfg.append(f"aaa authentication login default {auth['login_default']}")
    authz = aaa.get("authorization", {})
    if "exec_default" in authz:
        cfg.append(f"aaa authorization exec default {authz['exec_default']}")
    return cfg


def build_static_routes(device):
    routes = device.get("static_routes", [])
    cfg = []
    for route in routes:
        vrf = route.get("vrf")
        prefix = ipaddress.ip_network(route["prefix"], strict=False)
        nexthop = route["next_hop"]
        if vrf:
            cfg.append(
                f"ip route vrf {vrf} {prefix.network_address} {prefix.netmask} {nexthop}"
            )
        else:
            cfg.append(
                f"ip route {prefix.network_address} {prefix.netmask} {nexthop}"
            )
    return cfg


def build_line_vty(device):
    line = device.get("line_vty")
    if not line:
        return []
    cfg = ["line vty 0 4"]
    if line.get("login_local"):
        cfg.append(" login local")
    if "transport_input" in line:
        cfg.append(f" transport input {line['transport_input']}")
    return cfg