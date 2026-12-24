"""loona-local: a tiny clean-room client for the Loona robot's LAN channel.

Status: skeleton. Discovery and framing are written; the TLS handshake and the exact
endianness/ports are confirmed only against a live robot. You supply your own client
certificate (PEM) converted from your own app install. No vendor code or keys here.
"""
import socket, struct, ssl, sys

SERVICE = "_MII._tcp.local."          # mDNS service type to look for
DRIVE = 100900                        # command channel for driving
CMD_ALL, CMD_START, CMD_ACTION = 103, 101, 104
INIT, PULSE = 1, 2                    # connection init, heartbeat


def discover(timeout=5):
    """Return (ip, port) of the robot via mDNS. Needs `zeroconf` (pip install zeroconf)."""
    from zeroconf import Zeroconf, ServiceBrowser, ServiceStateChange
    found = {}

    def on(zc, stype, name, state):
        if state is ServiceStateChange.Added:
            info = zc.get_service_info(stype, name)
            if info and info.parsed_addresses():
                found["ip"], found["port"] = info.parsed_addresses()[0], info.port

    zc = Zeroconf()
    ServiceBrowser(zc, SERVICE, handlers=[on])
    try:
        import time
        end = time.time() + timeout
        while time.time() < end and not found:
            time.sleep(0.2)
    finally:
        zc.close()
    return found or None


def _ints(*vals, big=True):
    order = ">" if big else "<"
    return b"".join(struct.pack(order + "i", v) for v in vals)


def frame(body, big=True):
    """4-byte length header + body."""
    order = ">" if big else "<"
    return struct.pack(order + "i", len(body)) + body


def drive(speed=0, radian=0, l_waist=0, r_waist=0, l_ear=0, r_ear=0, big=True):
    """Build the 'all control' drive command body."""
    return frame(_ints(DRIVE, CMD_ALL, speed, radian, l_waist, r_waist, l_ear, r_ear, big=big), big=big)


class Loona:
    def __init__(self, ip, port, cert_pem, key_pem, ca_pem=None):
        ctx = ssl.create_default_context(cafile=ca_pem) if ca_pem else ssl._create_unverified_context()
        ctx.load_cert_chain(cert_pem, key_pem)
        ctx.check_hostname = False
        if not ca_pem:
            ctx.verify_mode = ssl.CERT_NONE
        raw = socket.create_connection((ip, port), timeout=6)
        self.s = ctx.wrap_socket(raw)

    def send(self, frame_bytes):
        self.s.sendall(frame_bytes)

    def init(self):
        self.send(frame(_ints(INIT)))

    def pulse(self):
        self.send(frame(_ints(PULSE)))

    def close(self):
        self.s.close()


if __name__ == "__main__":
    r = discover()
    print("found:" if r else "no Loona on the network yet", r or "")
    sys.exit(0 if r else 1)
