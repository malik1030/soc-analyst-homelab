# D1 test plan

## 1. Rule logic check (wazuh-logtest)
On wazuh-server: `sudo /var/ossec/bin/wazuh-logtest`, then paste these **hand-written** lines one at a time. Rule 100101 should fire on the 4th.

```
Dec  3 10:00:01 linux-endpoint sshd[1001]: Failed password for invalid user admin from 10.10.10.50 port 40001 ssh2
Dec  3 10:00:21 linux-endpoint sshd[1002]: Failed password for invalid user oracle from 10.10.10.50 port 40002 ssh2
Dec  3 10:00:41 linux-endpoint sshd[1003]: Failed password for invalid user test from 10.10.10.50 port 40003 ssh2
Dec  3 10:01:01 linux-endpoint sshd[1004]: Failed password for invalid user postgres from 10.10.10.50 port 40004 ssh2
```

Windows rules can't be fully tested in wazuh-logtest. The Windows parent rules only match events that arrive from a real event channel. Rule 100103 is tested live only.

## 2. Live simulation (from kali-attacker)
Create `users.txt` with 5 made-up usernames and test one password against all of them, one attempt every few seconds:

```bash
# Linux target
hydra -L users.txt -p 'NotTheRealPassword1' -t 1 -W 3 ssh://10.10.10.30

# Windows target (SMB must be reachable: allow File and Printer Sharing on the lab VM's firewall)
nxc smb 10.10.10.20 -u users.txt -p 'NotTheRealPassword1'
```

## 3. Evidence to save
- [ ] wazuh-logtest output showing rule 100101 → `evidence/logtest-100101.txt`
- [ ] Dashboard alert for 100101/100102 → `screenshots/D1-linux-alert.png`
- [ ] Dashboard alert for 100103 → `screenshots/D1-windows-alert.png`
- [ ] Alert JSON exported → `evidence/`
- [ ] Notes: did it fire when expected? Any noise?
