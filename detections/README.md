# Detections

Each detection gets its own folder, for example `D3-suspicious-powershell/`, containing:

| File | Contents |
|---|---|
| `rule.xml` | The Wazuh rule I wrote |
| `README.md` | What it detects, why the logic works, ATT&CK mapping, known false positives, what it **misses** |
| `test.md` | Exact steps to trigger it, the `wazuh-logtest` output, and the live alert |
| `evidence/` | Real alert JSON and screenshots from my lab |

## Rule ID range

Wazuh reserves IDs below 100000 for its own rules. My rules use **100100–100199**, so they never clash with or overwrite built-in rules after an upgrade.

## Testing standard

A rule is only marked as working when both of these are true:
1. `wazuh-logtest` shows it firing on a sample log line
2. A live simulation in the lab produces the alert in the dashboard

No detections yet. They start in Phase 2.
