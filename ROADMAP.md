# Roadmap

Each item is ticked only after I've run it and saved real evidence: a screenshot, an alert export, or a log sample.

## Phase 1: Design and structure
- [x] Repository structure
- [x] Architecture and IP plan
- [x] Lab build guide, parts 1–3
- [ ] Network and VMs built on my PC

## Phase 2a: Rules and configs (done offline)
- [x] Checked the built-in Wazuh ruleset (v4.14.11) for existing coverage
- [x] Custom rules D1, D3, D4, D6, D7 written (16 rules, IDs 100101–100162)
- [x] Suricata local rules for D5, tested against a synthetic pcap
- [x] Regex tests with PCRE2 (58 cases) + Suricata tests (6)
- [x] Agent configs (Windows: Sysmon + PowerShell; Linux: Suricata + real-time FIM on sudoers)
- [x] Test plan for every detection

## Phase 2b: Build and verify live
- [ ] Wazuh server installed. Version recorded
- [ ] Windows endpoint: Sysmon + PowerShell logging + agent
- [ ] Linux endpoint: SSH + Suricata + agent
- [ ] `clean-baseline` snapshots taken
- [ ] `wazuh-analysisd -t` passes with local_rules.xml loaded
- [ ] D1 verified live
- [ ] D2 verified live (built-in 5763 → 40112 sequence)
- [ ] D3 verified live
- [ ] D4 verified live
- [ ] D5 verified live
- [ ] D6 verified live
- [ ] D7 verified live (including the Sysmon Event 3 coverage check)
- [ ] False-positive notes for every rule

## Later
- [ ] Wazuh active response: automatically block an IP after brute force (tested in the lab only)
- [ ] Detection coverage map in the ATT&CK Navigator
