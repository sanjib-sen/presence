"""Cognitum Seed connectivity check + simple presence watcher.

    uv run seed_check.py            # one-shot health report
    uv run seed_check.py --watch    # poll sensors and print presence changes
"""

import argparse
import time
import warnings

import httpx
from cognitum.seed import SeedClient

SEED = "https://169.254.42.1:8443"  # USB link-local address (en9 "Cognitum Seed")
API = f"{SEED}/api/v1"

warnings.filterwarnings("ignore", message=".*TLS verification disabled.*")


def get(http: httpx.Client, path: str) -> dict:
    r = http.get(f"{API}/{path}", timeout=5)
    r.raise_for_status()
    return r.json()


def report(http: httpx.Client) -> None:
    with SeedClient(SEED) as seed:
        st, ident, pair = seed.status(), seed.identity(), seed.pair.status()
    print(f"Seed {st.device_id}  fw {ident.extra.get('firmware_version')}  "
          f"uptime {st.uptime_secs // 3600}h  vectors {st.total_vectors}  "
          f"paired={pair.paired} ({pair.client_count} clients)")

    sensors = get(http, "sensor/list")
    print(f"Sensor subsystem: enabled={sensors['enabled']} healthy={sensors['healthy']}")
    for s in sensors["sensors"]:
        where = f"GPIO{s['pin']}" if s["type"] == "gpio" else f"i2c {s['address']}"
        print(f"  - {s['name']:<12} {where}")

    cop = get(http, "sensor/coprocessor/status")
    print(f"ESP32 CSI coprocessor: {'connected ' + cop['device'] if cop['connected'] else 'NOT connected'}"
          f"  (frames {cop['frames_received']})")

    sources = {s["sensor"] for s in get(http, "sensor/stream")["samples"]}
    print(f"Live stream sources: {sorted(sources)}")
    if sources <= {"synthetic"}:
        print("  !! Only synthetic data: no physical sensor is feeding the Seed yet.")

    drift = get(http, "sensor/drift/status")
    print(f"Drift: score={drift['current_drift_score']:.3f} drifting={drift['drifting']}")


def watch(http: httpx.Client, interval: float) -> None:
    """Presence = PIR motion high, or the embedding drift detector firing."""
    present = None
    print("Watching (Ctrl-C to stop)...")
    while True:
        samples = get(http, "sensor/stream")["samples"]
        pir = [s["value"] for s in samples if s["sensor"] == "pir-motion"]
        drift = get(http, "sensor/drift/status")
        now = bool(pir and max(pir) > 0.5) or drift["drifting"]
        if now != present:
            src = "PIR" if pir else "drift only (no PIR data)"
            print(f"{time.strftime('%H:%M:%S')}  {'PRESENT' if now else 'empty'}  "
                  f"[{src}, drift={drift['current_drift_score']:.3f}]")
            present = now
        time.sleep(interval)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--watch", action="store_true")
    ap.add_argument("--interval", type=float, default=1.0)
    args = ap.parse_args()
    with httpx.Client(verify=False) as http:  # Seed uses a self-signed cert
        report(http)
        if args.watch:
            watch(http, args.interval)
