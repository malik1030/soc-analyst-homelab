# D7: Suspicious outbound connections

**Rules:** 100160 (PowerShell to the internet), 100161 (LOLBins to the internet), 100162 (known attack-tool ports) · **ATT&CK:** T1071, T1218, T1571 · **Status:** regexes tested; not yet tested live

## What it detects
| Rule | Pattern |
|---|---|
| 100160 | `powershell.exe` connecting to a **public** IP |
| 100161 | `mshta`, `rundll32`, `regsvr32`, `certutil`, `bitsadmin`, `wscript`, `cscript`, `msbuild` or `installutil` connecting to a public IP |
| 100162 | Any process connecting to port 4444, 1337, 31337, 6667 or 5555 |

The binaries in 100161 are "living off the land" binaries (LOLBins). They're legitimate Windows programs that attackers use to download or run code, because they're signed by Microsoft and often allowed through. On a normal workstation they rarely need the internet.

## How "public" is decided
The destination field uses `negate="yes"` with a regex for private and local ranges (10/8, 172.16/12, 192.168/16, 127/8, 169.254/16, IPv6 loopback and link-local). The rule fires when the regex does **not** match. The 172.16–172.31 range is the easy one to get wrong: 172.32.x.x and 172.15.x.x are public. Both are tested in `tests/test_rule_regexes.py`.

## Depends on the Sysmon config
Sysmon only logs network connections (Event 3) for the processes and ports its config includes. If a connection isn't in the Sysmon log, no Wazuh rule can see it. Checking that is part of the test.

## Likely false positives
- PowerShell update checks, the PowerShell Gallery (`Install-Module`), admin scripts calling APIs
- `certutil` checking certificate revocation lists (CRLs) over HTTP

## What it misses
- C2 over normal browsers or other processes on port 443 (most real C2 today)
- C2 that goes through a proxy, since the destination IP is then the proxy
