# loona-local — an unofficial local client for the Loona petbot

Control the **Loona** robot (KEYi Tech) from your own computer, over your home WiFi,
without the official app and without the cloud.

> ⚠️ **Work in progress.** Unofficial and not affiliated with KEYi Tech. Use with a robot
> you own. No warranty — you can brick hardware if you push bad firmware, so this project
> never touches firmware.

## Why
Loona has no official SDK. But the app controls and views the robot **locally** on the LAN.
This project talks that same local channel so your own software — or your own AI — can:

- discover the robot on the network,
- drive it (wheels, waist, ears) and play built-in actions,
- read battery and state,
- (planned) view the local camera.

## How it works (high level)
1. **Discover** the robot by mDNS/Bonjour (service type `_MII._tcp`) → its IP and port.
2. **Connect** over a TLS TCP socket.
3. **Frame**: 4-byte length header + body; body is a command channel + integer args.
4. **Keep alive**: send a heartbeat well under the robot's timeout.
5. **Camera** (planned): the local RTSP stream.

See `PROTOCOL.md` for the wire details.

## What this repo does NOT contain
No decompiled vendor code, no vendor certificates, no private keys. You bring your own
robot and your own credentials. This is clean-room interop for interoperability.

## Status
- [ ] mDNS discovery
- [ ] TLS connection + handshake
- [ ] drive commands (wheels / waist / ears)
- [ ] battery + state
- [ ] local camera (RTSP)

## License
MIT — see `LICENSE`.
