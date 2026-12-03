"""Build a SYNTHETIC pcap to test configs/suricata/local.rules offline.

Nothing here is captured traffic. Packets are generated with Scapy so that
each scenario is known in advance and the expected alerts can be asserted.

Scenarios (lab addressing, 10.10.10.0/24):
  A  kali 10.10.10.50 SYN-scans linux-endpoint 10.10.10.30 ports 1-100
     in ~2 s                                  -> expect sid 1000001
  B  win-endpoint 10.10.10.20 opens 15 HTTPS connections to the Wazuh
     server in 10 s (below threshold)         -> expect NO alert
  C  kali 10.10.10.50 opens 12 SSH connections to 10.10.10.30 in 30 s
                                              -> expect sid 1000002
  D  10.10.10.60 sends 8 SSH SYNs in 60 s (below threshold) -> expect NO alert

Usage: python3 tests/make_test_pcap.py out.pcap
"""

import sys

from scapy.all import IP, TCP, Ether, wrpcap

BASE = 1_765_000_000.0  # fixed start time so the pcap is reproducible


def syn(src, dst, dport, t, sport):
    p = Ether() / IP(src=src, dst=dst) / TCP(sport=sport, dport=dport, flags="S", seq=1000)
    p.time = BASE + t
    return p


def build():
    pkts = []
    # A: fast port scan, 100 ports in 2 s
    for i, port in enumerate(range(1, 101)):
        pkts.append(syn("10.10.10.50", "10.10.10.30", port, i * 0.02, 40000 + i))
    # B: normal client, 15 connections to 443 over 10 s
    for i in range(15):
        pkts.append(syn("10.10.10.20", "10.10.10.10", 443, 100 + i * 0.66, 50000 + i))
    # C: SSH guessing tool, 12 new connections in 30 s
    for i in range(12):
        pkts.append(syn("10.10.10.50", "10.10.10.30", 22, 200 + i * 2.5, 41000 + i))
    # D: below threshold, 8 SSH connections in 60 s
    for i in range(8):
        pkts.append(syn("10.10.10.60", "10.10.10.30", 22, 300 + i * 7.5, 42000 + i))
    return sorted(pkts, key=lambda p: p.time)


if __name__ == "__main__":
    wrpcap(sys.argv[1] if len(sys.argv) > 1 else "synthetic-test.pcap", build())
