# Roadmap

Each item is ticked only after I've run it and saved real evidence: a screenshot, an alert export, or a log sample.

## Phase 1: Design and structure
- [x] Repository structure
- [x] Architecture and IP plan
- [x] Lab build guide, parts 1–3
- [ ] Network and VMs built on my PC

## Phase 2: Build and detect
- [ ] Wazuh server installed. Version recorded
- [ ] Windows endpoint: Sysmon + PowerShell logging + agent
- [ ] Linux endpoint: SSH + Suricata + agent
- [ ] `clean-baseline` snapshots taken
- [ ] D1 Failed logins: rule, simulation, evidence
- [ ] D2 Brute force with eventual success
- [ ] D3 Suspicious PowerShell
- [ ] D4 Endpoint persistence baseline
- [ ] D5 Suricata network alerts into Wazuh
- [ ] D6 Privilege escalation
- [ ] D7 Suspicious outbound connections
- [ ] Each rule tested with `wazuh-logtest` and a live simulation
- [ ] False-positive notes for every rule

## Later
- [ ] Wazuh active response: automatically block an IP after brute force (tested in the lab only)
- [ ] Detection coverage map in the ATT&CK Navigator
