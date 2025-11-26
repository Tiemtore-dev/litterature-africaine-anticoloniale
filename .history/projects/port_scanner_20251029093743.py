#!/usr/bin/env python3
"""
Port Scanner (TCP) rapide avec threading.
Usage: python3 port_scanner.py 192.168.1.10 1 1024
"""
import socket
import sys
import threading
from queue import Queue


def scan_port(host: str, port: int, timeout: float = 0.5) -> bool:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            return result == 0
    except Exception:
        return False


def worker(host: str, q: Queue, open_ports: list[int]):
    while True:
        port = q.get()
        if port is None:
            break
        if scan_port(host, port):
            open_ports.append(port)
        q.task_done()


def run(host: str, start_port: int, end_port: int, threads: int = 200):
    q: Queue = Queue()
    open_ports: list[int] = []
    thread_list = []

    for _ in range(threads):
        t = threading.Thread(target=worker, args=(host, q, open_ports), daemon=True)
        t.start()
        thread_list.append(t)

    for p in range(start_port, end_port + 1):
        q.put(p)

    q.join()

    for _ in thread_list:
        q.put(None)
    for t in thread_list:
        t.join()

    for p in sorted(open_ports):
        print(f"OPEN {p}/tcp")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python3 port_scanner.py <host> <start_port> <end_port>")
        sys.exit(1)
    host = sys.argv[1]
    start = int(sys.argv[2])
    end = int(sys.argv[3])
    if start < 1 or end > 65535 or start > end:
        print("Plage de ports invalide.")
        sys.exit(1)
    run(host, start, end)


