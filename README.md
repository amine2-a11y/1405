# Amine PS4 — Offline bundle

This archive contains the Amine PS4 host, DiamondX HEN, and the bundled REX
module. The interface and local assets are packaged for offline use through
the PS4 browser's Application Cache.

## Local HTTPS host

From the `Aaa11/diamondx` directory run:

```sh
python host.py
```

The host serves the complete `Aaa11` project root. Open
`https://<HOST-IP>/` in the PS4 browser. Allow the initial cache download to
finish before disconnecting from the network.

## Compatibility notes

- DiamondX PS4 module: documented for firmware 9.00–14.02.
- The main launcher has separate paths for other firmware ranges shown in
  its own firmware selector. Do not force an unsupported exploit.
- AppCache is legacy technology and requires browser support.
- Offline caching does not guarantee a successful jailbreak. Test on the
  target console and firmware.

See `AUDIT-OFFLINE-REV22.txt` for static validation and limitations.
Third-party components retain their own license and credit files.
