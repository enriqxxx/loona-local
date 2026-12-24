# Local protocol notes (clean-room, for interoperability)

Written from observing the local channel, not copied from vendor source. Everything here
is **unconfirmed until tested on a live robot** — treat it as a map, not gospel.

## Discovery
- mDNS service type `_MII._tcp`. Resolving it yields host + port. The port is dynamic,
  so it must come from discovery.

## Transport
- TCP with TLS. The robot validates a client certificate that ships inside the vendor
  app; you must supply your own copy from your own app install (not included here).

## Framing
- 4-byte length prefix, then the body. Integers are 4 bytes; endianness to confirm live.

## Command channels (integer ids)
- Drive channel `100900`:
  - `103` all-control: speed, radian, left-waist, right-waist, left-ear, right-ear
  - `101` / `104` startup + action number
- Heartbeat `2` (send well under the robot's ~15 s timeout), init `1`
- Battery `3`, mode `4`, version `8`

## Camera (planned)
- Local RTSP on port 554, H.264/H.265, RTP/AVP unicast.
