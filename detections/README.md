# Detections

| Folder | Rules |
|---|---|
| [D1-password-spraying](D1-password-spraying/) | 100101, 100102, 100103 |
| [D2-brute-force-success](D2-brute-force-success/) | built-in 5763, 60204, 40112 |
| [D3-suspicious-powershell](D3-suspicious-powershell/) | 100120, 100121, 100122 |
| [D4-persistence](D4-persistence/) | 100130, 100131, 100132 |
| [D5-network-scan](D5-network-scan/) | Suricata 1000001, 1000002 → 100150 |
| [D6-privilege-escalation](D6-privilege-escalation/) | 100140, 100141, 100142 |
| [D7-suspicious-outbound](D7-suspicious-outbound/) | 100160, 100161, 100162 |

Each folder has:
- `README.md`: what it detects, why the logic works, ATT&CK mapping, likely false positives, and what it **misses**
- `test.md`: safe simulation steps and the evidence to collect
- `evidence/` (added when tested): real alert JSON and logtest output from my lab

## Rule ID range
Wazuh reserves IDs below 100000 for its own rules. Mine use **100100–100199**, so they never clash with built-in rules after an upgrade. Suricata local rules use SIDs **1000000+**.

## Status levels
1. **Written:** rule exists and is checked against the official ruleset (parent IDs, groups, field names)
2. **Offline-tested:** `pytest tests/` passes
3. **Verified:** fired in the live lab on the expected simulation, evidence saved

Nothing is Verified yet.
