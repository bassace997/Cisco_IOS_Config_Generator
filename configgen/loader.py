import yaml

def load_devices(path: str):
    with open(path) as f:
        return yaml.safe_load(f)