# D5 test plan

## Offline (done)
```bash
sudo apt install suricata pcre2-utils && pip install scapy pytest
pytest tests/test_suricata_rules.py -v
```

## Live (kali-attacker → linux-endpoint)
```bash
sudo nmap -sS -p 1-1000 10.10.10.30          # expect SID 1000001 -> Wazuh 100150
sudo nmap -sS -T1 -p 20-25 10.10.10.30       # slow scan: expect NOTHING (known limitation)
```

Check on linux-endpoint:
```bash
sudo tail -f /var/log/suricata/eve.json | grep '"event_type":"alert"'
```

## Evidence to save
- [ ] Suricata alert in eve.json → `evidence/eve-alert.json`
- [ ] Wazuh alert 100150 → `screenshots/D5-wazuh-alert.png`
- [ ] Wireshark capture of the scan showing SYN → RST/ACK for closed ports, SYN/ACK for open ones → `screenshots/D5-wireshark.png`
- [ ] Note: did the slow scan really go undetected?
