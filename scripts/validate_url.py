#!/usr/bin/env python3
import ipaddress
import socket
import sys
from urllib.parse import urlparse

ALLOWED_HOSTS = {"localhost", "127.0.0.1", "::1"}

def is_loopback(host: str) -> bool:
    if host in ALLOWED_HOSTS:
        return True
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        try:
            ip = ipaddress.ip_address(socket.gethostbyname(host))
        except Exception:
            return False
    return ip.is_loopback

def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_url.py <url>", file=sys.stderr)
        return 2
    parsed = urlparse(sys.argv[1])
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        print("URL must be http(s) and include a hostname", file=sys.stderr)
        return 2
    if not is_loopback(parsed.hostname):
        print(f"Refusing non-local URL: {sys.argv[1]}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
