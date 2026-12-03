# D2: Brute force, then a successful login

**Rules:** built-in 5763 (SSH brute force), 60204 (Windows), **40112** (failures followed by a success) · **ATT&CK:** T1110.001, T1078 · **Status:** not yet tested in the lab

## Why there's no custom rule here
I checked the ruleset before writing one. Wazuh already has:
- **5763:** 8 SSH authentication failures from one IP in 120 s (level 10)
- **40112:** a successful login from an IP that just triggered a multiple-failures alert (level 12)

40112 is exactly the detection I planned, so the work here is to **prove it fires in my lab** and understand how it works. Not every detection needs a new rule. Knowing what the SIEM already does is part of the job.

## How 40112 works
- `<if_group>authentication_success</if_group>`: the current event is a successful login
- `<if_matched_group>authentication_failures</if_matched_group>`: within the timeframe (240 s), a rule in the `authentication_failures` group already fired. That group belongs to the *brute-force* rules like 5763, not to single failures.
- `<same_source_ip />`: the IPs must match

So 40112 only fires if the brute-force alert fired first. Fewer than 8 failures before the success means no 40112.

## My Python version
[ssh-bruteforce-detector](https://github.com/malik1030/ssh-bruteforce-detector) does the same thing offline, with adjustable thresholds, and its tests document exactly where it fails.

## What it misses
- Success more than 4 minutes after the brute force
- Success from a different IP than the guessing (attacker tests passwords from one host, logs in from another)
