def build_vrfs(device):
    vrfs = device.get("vrfs", [])
    cfg = []
    for vrf in vrfs:
        cfg.append(f"ip vrf {vrf['name']}")
        if "rd" in vrf:
            cfg.append(f" rd {vrf['rd']}")
        rt = vrf.get("route_targets", {})
        for imp in rt.get("import", []):
            cfg.append(f" route-target import {imp}")
        for exp in rt.get("export", []):
            cfg.append(f" route-target export {exp}")
    return cfg