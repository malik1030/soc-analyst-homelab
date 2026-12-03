# D2 test plan

## Setup (linux-endpoint)
Create a throwaway account just for this test, with a weak password that's in a small wordlist:
```bash
sudo useradd -m labuser && sudo passwd labuser
```
Delete it afterwards: `sudo userdel -r labuser`.

## Simulation (kali-attacker)
Create `pw.txt` with 10–12 wrong passwords followed by labuser's real one on the last line. **Don't commit this file.**
```bash
hydra -l labuser -P pw.txt -t 1 ssh://10.10.10.30
```

## Expected
1. Several 5760 alerts (single failures)
2. **5763** after 8 failures
3. **40112** when hydra finds the password and logs in

Run the Python tool on the same log to compare:
```bash
sudo python3 -m sshbf /var/log/auth.log
```

## Evidence to save
- [ ] Dashboard showing the 5760 → 5763 → 40112 sequence → `screenshots/D2-sequence.png`
- [ ] sshbf output for the same attack → `evidence/sshbf-output.txt`
- [ ] Notes: did 5763 and the tool agree on the timing?
