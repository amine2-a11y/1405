#!/usr/bin/env python3
"""Serve the complete Amine PS4 folder over HTTPS for the PS4 browser."""
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from ssl import PROTOCOL_TLS_SERVER, SSLContext

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CERTIFICATE = Path(__file__).resolve().parent / "localhost.pem"

def main():
    context = SSLContext(PROTOCOL_TLS_SERVER)
    context.load_cert_chain(str(CERTIFICATE))
    handler = partial(SimpleHTTPRequestHandler, directory=str(PROJECT_ROOT))
    server = HTTPServer(("0.0.0.0", 443), handler)
    server.socket = context.wrap_socket(server.socket, server_side=True)
    print("Amine PS4 local host is running.")
    print("Open https://<HOST-IP>/ in the PS4 browser.")
    print("Project root:", PROJECT_ROOT)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\\nStopping Amine PS4 host.")
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
