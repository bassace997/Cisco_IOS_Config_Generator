import os
import sys

# Add parent directory to path so we can import configgen and features
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from configgen.loader import load_devices
from configgen.generator import generate_config

def main():
    devices = load_devices("examples/devices.yaml")
    os.makedirs("configs", exist_ok=True)

    for device in devices:
        cfg = generate_config(device)
        filename = os.path.join("configs", f"{device['name']}.cfg")
        with open(filename, "w") as f:
            f.write(cfg)
        print(f"Wrote {filename}")

if __name__ == "__main__":
    main()