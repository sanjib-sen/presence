"""Count and summarise UDP packets from the ESP32 on a port for N seconds."""
import socket, struct, sys, time, collections
port, secs = int(sys.argv[1]), float(sys.argv[2])
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.bind(("0.0.0.0", port)); s.settimeout(0.5)
end = time.time() + secs; kinds = collections.Counter(); srcs = set(); first = {}
while time.time() < end:
    try: d, a = s.recvfrom(4096)
    except socket.timeout: continue
    magic = struct.unpack("<I", d[:4])[0] if len(d) >= 4 else 0
    k = (hex(magic), len(d)); kinds[k] += 1; srcs.add(a[0]); first.setdefault(k, d)
print("sources:", srcs, "total:", sum(kinds.values()))
for k, n in kinds.most_common(): print(f"  magic={k[0]} len={k[1]} count={n} rate={n/secs:.1f}/s first={first[k][:48].hex()}")
