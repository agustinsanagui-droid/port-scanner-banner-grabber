#!/usr/bin/env python3
import socket
import sys
from datetime import datetime

PORT_START = 1
PORT_END = 200
TIMEOUT = 2

def grab_banner(sock):
    try:
        banner = sock.recv(1024)
        return banner.decode(errors="ignore").strip()
    except:
        return ""

def scan(target):
    print("="*60)
    print("Port Scanner + Banner Grabber")
    print(f"Target: {target}")
    print(f"Scanning ports {PORT_START}-{PORT_END}")
    print(f"Start time: {datetime.now()}")
    print("="*60)

    open_ports = []

    for port in range(PORT_START, PORT_END + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(TIMEOUT)

        result = s.connect_ex((target, port))

        if result == 0:
            banner = grab_banner(s)
            open_ports.append((port, banner))
            if banner:
                print(f"[OPEN] Port {port} | Banner: {banner}")
            else:
                print(f"[OPEN] Port {port} | No banner")

        s.close()

    print("\n" + "-"*60)
    print("Scan Complete")
    if open_ports:
        for port, banner in open_ports:
            if banner:
                print(f"Port {port}: {banner}")
            else:
                print(f"Port {port}: No banner")
    else:
        print("No open ports found.")
    print(f"End time: {datetime.now()}")
    print("-"*60)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 scanner.py <IP>")
        sys.exit(1)

    target_ip = sys.argv[1]

    try:
        target_ip = socket.gethostbyname(target_ip)
    except:
        print("Invalid target.")
        sys.exit(1)

    scan(target_ip)
