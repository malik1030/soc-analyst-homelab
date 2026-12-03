# D5: Network threats via Suricata

**Rules:** Suricata SIDs 1000001 (port scan), 1000002 (SSH connection flood) → Wazuh 100150 · **ATT&CK:** T1046, T1110 · **Status:** Suricata rules tested offline against a synthetic pcap; not yet tested live

## Pipeline
```
packets on linux-endpoint -> Suricata -> /var/log/suricata/eve.json -> Wazuh agent
  -> built-in 86601 ("Suricata: Alert", level 3) -> custom 100150 (level 8 if the signature contains SCAN)
```

## The Suricata rules ([configs/suricata/local.rules](../../configs/suricata/local.rules))
| SID | Fires when | Why |
|---|---|---|
| 1000001 | One source sends 20+ bare SYN packets into the lab within 10 s | Port scans (Nmap `-sS`) send a SYN to each port |
| 1000002 | One source opens 10+ new connections to port 22 within 60 s | Password-guessing tools open a new connection for most guesses |

**Alert volume.** My first version used `detection_filter`, which alerts on *every* packet after the threshold. One 2-second scan produced **76 alerts**. I switched to `threshold: type both`, which alerts once per window: now **1 alert per scan**. An analyst who gets 76 copies of the same alert starts ignoring them.

## Offline test
`tests/test_suricata_rules.py` generates a pcap with four scenarios (made with Scapy, not captured traffic) and checks:
| Scenario | Expected | Result |
|---|---|---|
| 100-port SYN scan in 2 s | 1× SID 1000001 | ✅ |
| 12 SSH connections in 30 s | 1× SID 1000002 | ✅ |
| 15 HTTPS connections from a normal client in 10 s | nothing | ✅ |
| 8 SSH connections in 60 s | nothing | ✅ |

## Limitations
- Suricata signatures can't count *distinct destination ports*, so 20+ fast connections to **one** port also match 1000001. A busy web client could trigger it.
- Slow scans (`nmap -T1`), one probe every 15 seconds, stay under the threshold.
- Suricata runs on linux-endpoint and only sees that host's traffic. Network-wide monitoring is in [network-security-monitoring-lab](https://github.com/malik1030/network-security-monitoring-lab).
