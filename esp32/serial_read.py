"""Read the ESP32's serial log for N seconds (optionally resetting it first)."""
import sys, time, serial
port, secs = sys.argv[1], float(sys.argv[2])
reset = len(sys.argv) > 3 and sys.argv[3] == "reset"
s = serial.Serial(port, 115200, timeout=0.2)
if reset:
    s.dtr = False; s.rts = True; time.sleep(0.15); s.rts = False
end = time.time() + secs
buf = b""
while time.time() < end:
    buf += s.read(4096)
sys.stdout.write(buf.decode("utf-8", "replace"))
