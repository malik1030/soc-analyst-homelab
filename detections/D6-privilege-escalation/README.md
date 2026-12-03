# D6: Privilege escalation

**Rules:** 100140 (Windows admin group), 100141 (Linux sudo group), 100142 (sudoers changed) · **ATT&CK:** T1098, T1548.003 · **Status:** regexes tested; not yet tested live

## What it detects
| Rule | Event | Built-in parent |
|---|---|---|
| 100140 | Account added to the local **Administrators** group (Windows 4732) | 60144, level 5 |
| 100141 | Linux user added to the **sudo** group (`usermod`/`gpasswd`) | 2947 / 2961, level 5 |
| 100142 | `/etc/sudoers` or a file in `/etc/sudoers.d/` changed or created (FIM) | 550 / 554 |

The built-in rules see all of these but rate them low (level 5), because group changes are common. Admin-level changes deserve more attention, so these rules raise the level when the group is the powerful one.

## Matching Administrators by SID, not name
100140 matches `targetSid = S-1-5-32-544` instead of the group name "Administrators". On French or Spanish Windows the group is "Administrateurs" or "Administradores", but the SID is the same on every Windows machine. A name-based rule silently fails on a non-English system.

## Why real-time FIM for sudoers
By default Wazuh's file integrity monitoring scans every **12 hours**. Someone who adds themselves to sudoers would have half a day of root access before anyone noticed. The agent config watches `/etc/sudoers*` in real time.

## Likely false positives
- Legitimate admin onboarding. In a real SOC this would be checked against change tickets.

## What it misses
- Privilege escalation via exploits (a kernel bug or a misconfigured SUID binary) that never touches groups or sudoers
- Admin rights granted through domain groups (no domain in this lab)
