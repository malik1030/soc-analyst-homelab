# SOC Analyst Home Lab

A small security operations centre I built at home on VirtualBox. Wazuh collects logs from a Windows endpoint (with Sysmon) and a Linux endpoint (with Suricata). I write detection rules for common attacker behaviour, trigger them with safe, controlled simulations, and investigate the alerts the way a tier-1 SOC analyst would.

This is version 2 of my lab. [Version 1](https://github.com/malik1030/wazuh-soc-home-lab) was a single Kali host running Wazuh in Docker. It detected SSH brute force using Wazuh's built-in rules. Version 2 adds a Windows endpoint, network detection, and rules I wrote myself.

> **Status: Phase 1, design and structure.** The architecture, IP plan and build guide are written. No detections have been built or tested yet. The table below is a plan, not a list of results. Each row is marked as done only once I have run it myself and saved the evidence.

## Lab at a glance

| VM | OS | Role | IP | RAM |
|---|---|---|---|---|
| `wazuh-server` | Ubuntu Server 24.04 | Wazuh manager, indexer and dashboard (all-in-one) | 10.10.10.10 | 4–6 GB |
| `win-endpoint` | Windows 11 (evaluation) | Monitored workstation: Sysmon, PowerShell logging, Wazuh agent | 10.10.10.20 | 4 GB |
| `linux-endpoint` | Ubuntu Server 24.04 | Monitored server: SSH, Suricata IDS, Wazuh agent | 10.10.10.30 | 2 GB |
| `kali-attacker` | Kali Linux | Runs the controlled attack simulations | 10.10.10.50 | 2 GB |

All four VMs sit on an isolated VirtualBox NAT Network (`soc-lab`, 10.10.10.0/24). See [docs/architecture.md](docs/architecture.md) for the diagrams and the reasoning behind each choice.

## Detection plan

| # | Detection | Data source | ATT&CK | Status |
|---|---|---|---|---|
| D1 | Repeated failed logins (Windows and Linux) | Windows Security 4625, sshd auth logs | T1110 | Planned |
| D2 | Brute force: many failures followed by a success | 4625 → 4624, sshd | T1110.001 | Planned |
| D3 | Encoded or download-cradle PowerShell | Sysmon 1, PowerShell 4104 | T1059.001, T1027 | Planned |
| D4 | Endpoint baseline: new services, Run keys, files in startup folders | Sysmon 1/11/13, Wazuh FIM | T1543.003, T1547.001 | Planned |
| D5 | Network threats seen by Suricata (scans, known-bad signatures) | Suricata `eve.json` | T1046 | Planned |
| D6 | Privilege escalation: user added to local Administrators, sudoers changed | Windows 4732, Linux auditd/FIM | T1098, T1548.003 | Planned |
| D7 | Suspicious outbound connections from scripting engines or to unusual ports | Sysmon 3 and 22 | T1071, T1571 | Planned |
| D8 | Investigation and report for each alert | All of the above | n/a | Planned, see [incident-response-casebook](https://github.com/malik1030/incident-response-casebook) |

Every detection will have its own folder under [`detections/`](detections/) containing the rule, what it catches, what it misses, how I tested it, and the real alert it produced.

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
detections/      one folder per detection: rule, test, evidence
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
