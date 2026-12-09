"""Provision one board for the signed link: Wi-Fi, receiver address, node ID and HMAC key.

    uv run --with "esptool>=5.0" --with esp-idf-nvs-partition-gen \\
        firmware/provision_signed.py --port /dev/cu.usbmodem1101 --node-id 3 \\
        --ssid SENYARDS --password-file ~/.sensing-wifi-pass --target-ip 192.168.1.51

Writes the board's whole settings area (NVS, 0x9000, 24 KB), like RuView's provision.py.
Each node's 32-byte key is created once and kept in --key-dir (default
~/.config/cognitum-sensing/keys/node<N>.key, readable only by you). Re-provisioning a node
reuses its key; the receiver reads the same directory. Keys are never printed.
"""

import argparse
import csv
import io
import os
import secrets
import subprocess
import sys
import tempfile

NVS_OFFSET, NVS_SIZE = 0x9000, 0x6000
DEFAULT_KEY_DIR = os.path.expanduser("~/.config/cognitum-sensing/keys")


def node_key(key_dir, node_id):
    os.makedirs(key_dir, mode=0o700, exist_ok=True)
    path = os.path.join(key_dir, f"node{node_id}.key")
    if not os.path.exists(path):
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(secrets.token_hex(32))
        print(f"Created a new key for node {node_id} in {path}")
    else:
        print(f"Reusing node {node_id}'s key from {path}")
    with open(path) as f:
        key = bytes.fromhex(f.read().strip())
    assert len(key) == 32
    return key


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", required=True)
    ap.add_argument("--node-id", type=int, required=True)
    ap.add_argument("--ssid", required=True)
    ap.add_argument("--password-file", required=True)
    ap.add_argument("--target-ip", required=True, help="receiver (Seed or laptop) address")
    ap.add_argument("--target-port", type=int, default=5006)
    ap.add_argument("--key-dir", default=DEFAULT_KEY_DIR)
    args = ap.parse_args()

    with open(os.path.expanduser(args.password_file)) as f:
        password = f.read().rstrip("\n")
    key = node_key(args.key_dir, args.node_id)

    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["key", "type", "encoding", "value"])
    w.writerow(["csi_cfg", "namespace", "", ""])
    w.writerow(["ssid", "data", "string", args.ssid])
    w.writerow(["password", "data", "string", password])
    w.writerow(["target_ip", "data", "string", args.target_ip])
    w.writerow(["target_port", "data", "u16", str(args.target_port)])
    w.writerow(["node_id", "data", "u8", str(args.node_id)])
    w.writerow(["hmac_key", "data", "hex2bin", key.hex()])

    with tempfile.TemporaryDirectory() as tmp:          # private dir: holds the password and key briefly
        csv_path, bin_path = os.path.join(tmp, "nvs.csv"), os.path.join(tmp, "nvs.bin")
        with open(csv_path, "w") as f:
            f.write(buf.getvalue())
        subprocess.run([sys.executable, "-m", "esp_idf_nvs_partition_gen", "generate",
                        csv_path, bin_path, hex(NVS_SIZE)], check=True, stdout=subprocess.DEVNULL)
        subprocess.run([sys.executable, "-m", "esptool", "--port", args.port, "--baud", "460800",
                        "write-flash", hex(NVS_OFFSET), bin_path], check=True)
    print(f"Node {args.node_id}: SSID {args.ssid}, receiver {args.target_ip}:{args.target_port}, key set.")


if __name__ == "__main__":
    main()
