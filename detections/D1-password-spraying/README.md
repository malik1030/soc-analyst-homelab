# D1: Password spraying

**Rules:** 100101, 100102 (Linux SSH), 100103 (Windows) · **ATT&CK:** T1110.003 · **Status:** written, not yet tested in the lab

## What it detects
One source trying **many different usernames** in a short time. A sprayer tries one or two common passwords (`Summer2026!`) against lots of accounts. That keeps each account under its lockout limit, so a rule that only counts failures *per account* never fires.

## Why a custom rule
Wazuh already alerts on plain brute force: 8 SSH failures in 2 minutes (5763), and repeated Windows failures (60204). Neither checks whether the *usernames* are different, and that is the signature of spraying.

## Logic
| Rule | Counts | Same | Must differ | Window |
|---|---|---|---|---|
| 100101 | SSH failures for **non-existent** users (5710) | source IP | `srcuser` | 4 in 300 s |
| 100102 | SSH failures for **real** users (5760) | source IP | `user` | 4 in 300 s |
| 100103 | Windows 4625 failures (60122) | `ipAddress` | `targetUserName` | 4 in 300 s |

Two Linux rules are needed because Wazuh's sshd decoder stores the username in a different field for invalid users (`srcuser`) than for real ones (`user`). I found that by reading the decoder source.

## Likely false positives
- A shared jump host or a NAT gateway where many real users fail at the same time
- A vulnerability scanner doing authenticated checks

## What it misses
- Spraying slower than 4 accounts per 5 minutes
- Spraying from many IPs, each trying only one or two accounts
