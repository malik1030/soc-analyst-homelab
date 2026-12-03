# SOC Analyst Home Lab

A small security operations centre I built at home on VirtualBox. Wazuh collects logs from a Windows endpoint (with Sysmon) and a Linux endpoint (with Suricata). I write detection rules for common attacker behaviour, trigger them with safe, controlled simulations, and investigate the alerts the way a tier-1 SOC analyst would.

This is version 2 of my lab. [Version 1](https://github.com/malik1030/wazuh-soc-home-lab) was a single Kali host running Wazuh in Docker. It detected SSH brute force using Wazuh's built-in rules. Version 2 adds a Windows endpoint, network detection, and rules I wrote myself.

> **Status: Phase 2, rules written, lab not yet built.** All detection rules and agent configs are written and tested **offline**: the regexes with PCRE2, and the Suricata rules against a synthetic packet capture. None has been tested in the live lab yet. A detection is only marked *Verified* once I've run the simulation on my own VMs and saved the evidence.

## Lab at a glance

| VM | OS | Role | IP | RAM |
|---|---|---|---|---|
| `wazuh-server` | Ubuntu Server 24.04 | Wazuh manager, indexer and dashboard (all-in-one) | 10.10.10.10 | 6 GB (8 recommended) |
| `win-endpoint` | Windows 11 (evaluation) | Monitored workstation: Sysmon, PowerShell logging, Wazuh agent | 10.10.10.20 | 4 GB |
| `linux-endpoint` | Ubuntu Server 24.04 | Monitored server: SSH, Suricata IDS, Wazuh agent | 10.10.10.30 | 2 GB |
| `kali-attacker` | Kali Linux | Runs the controlled attack simulations | 10.10.10.50 | 2 GB |

All four VMs sit on an isolated VirtualBox NAT Network (`soc-lab`, 10.10.10.0/24). See [docs/architecture.md](docs/architecture.md) for the diagrams and the reasoning behind each choice.

## Detections

| # | Detection | Rules | ATT&CK | Status |
|---|---|---|---|---|
| [D1](detections/D1-password-spraying/) | Password spraying (Linux SSH + Windows) | custom 100101–100103 | T1110.003 | Written · offline-tested |
| [D2](detections/D2-brute-force-success/) | Brute force, then a successful login | built-in 5763, 60204, **40112** | T1110.001, T1078 | Built-in, to verify live |
| [D3](detections/D3-suspicious-powershell/) | Encoded PowerShell, download cradles | custom 100120–100122 | T1059.001, T1027, T1105 | Written · offline-tested |
| [D4](detections/D4-persistence/) | Run keys, user Startup folder, suspicious services | custom 100130–100132 | T1547.001, T1543.003 | Written · offline-tested |
| [D5](detections/D5-network-scan/) | Port scan and SSH connection flood (Suricata) | Suricata 1000001–2 → 100150 | T1046, T1110 | Written · offline-tested with pcap |
| [D6](detections/D6-privilege-escalation/) | Added to Administrators / sudo, sudoers changed | custom 100140–100142 | T1098, T1548.003 | Written · offline-tested |
| [D7](detections/D7-suspicious-outbound/) | PowerShell / LOLBins to the internet, attack-tool ports | custom 100160–100162 | T1071, T1218, T1571 | Written · offline-tested |
| D8 | Investigation and report for each alert | n/a | n/a | Phase 4, see [incident-response-casebook](https://github.com/malik1030/incident-response-casebook) |

**Offline-tested** means `pytest tests/` passes: 58 regex cases run through `pcre2grep` (the engine Wazuh uses), plus 6 Suricata tests on a generated pcap. **Verified** means it fired in the live lab, with evidence saved. No detection is Verified yet.

**What I learned before writing a single rule:** I read Wazuh's built-in ruleset (v4.14.11) first. It already covers SSH brute force (5763) and "failures followed by a success" (40112), so I didn't write my own versions of those. The custom rules go where the built-ins are silent (level 0) or missing, and each detection's README says which.

Each detection folder has a README (what it catches, why, false positives, what it misses) and a `test.md` (safe simulation steps and the evidence to collect). All custom rules are in [configs/wazuh/local_rules.xml](configs/wazuh/local_rules.xml).

## Tools and why I use them

| Tool | What it does | Why it's in this lab |
|---|---|---|
| **Wazuh** | Open-source SIEM/XDR. Agents collect logs, and the manager matches them against rules | Free, widely used, and its rule language is close to what SOC teams tune every day |
| **Sysmon** | Microsoft tool that logs detailed process, network, file and registry activity on Windows | Default Windows logs don't show command lines or network connections per process. Sysmon does |
| **Suricata** | Network intrusion detection engine | Shows what happened on the wire, not just on the host |
| **Wireshark** | Packet capture and analysis | To confirm what Suricata alerted on by looking at the actual packets |
| **MITRE ATT&CK** | Public catalogue of attacker techniques | Gives each detection a shared vocabulary and shows coverage gaps |
| **Python** | Scripting | Log parsing and triage helpers, plus the standalone [ssh-bruteforce-detector](https://github.com/malik1030/ssh-bruteforce-detector) |
| **Atomic Red Team** | Library of small, documented attack tests | Lets me trigger a technique safely and repeatably instead of using real malware |

## Repository layout

```
docs/            architecture, lab build guide, publishing checklist
configs/         Wazuh, Sysmon and Suricata configuration I changed (sanitised)
detections/      one folder per detection: explanation, test plan, evidence
tests/           offline tests: rule regexes (PCRE2) and Suricata rules (synthetic pcap)
simulations/     how each attack was simulated, and the safety rules I follow
investigations/  short triage notes; full write-ups live in the casebook repo
scripts/         Python helpers
screenshots/     real screenshots only, named by detection ID
```

## Rebuild it yourself

Start with [docs/lab-setup.md](docs/lab-setup.md). It assumes a Windows PC with 16 GB of RAM and VirtualBox.

## Related repositories

- [wazuh-soc-home-lab](https://github.com/malik1030/wazuh-soc-home-lab): lab version 1
- [network-security-monitoring-lab](https://github.com/malik1030/network-security-monitoring-lab): network design, pfSense and Suricata
- [incident-response-casebook](https://github.com/malik1030/incident-response-casebook): full investigation write-ups
- [ssh-bruteforce-detector](https://github.com/malik1030/ssh-bruteforce-detector): Python tool used in D1 and D2

## Honesty note

Everything here was built and run in my own isolated lab. Attacks are simulations I ran against my own VMs. Nothing in this repository comes from a real organisation or a real incident.
