import sys, time, serial
s = serial.Serial(sys.argv[1], 115200, timeout=1)
def tx(b): s.write(b); time.sleep(0.3)
tx(b"\r\x03\x03"); time.sleep(0.5); s.read(8192)
tx(b"\x01")  # raw REPL
code = b"""
import network, time
w = network.WLAN(network.STA_IF); w.active(True); time.sleep(1)
for i in range(3):
    r = w.scan()
    print('SCAN', i, len(r))
    for x in sorted(r, key=lambda t: -t[3]): print('  ', x[0], 'ch', x[2], 'rssi', x[3], 'auth', x[4])
    time.sleep(1)
"""
s.write(code + b"\x04")
end = time.time() + 40; out = b""
while time.time() < end:
    out += s.read(4096)
    if out.count(b"\x04") >= 2: break
print(out.decode("utf-8", "replace"))
