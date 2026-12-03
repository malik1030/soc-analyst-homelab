# D4: Persistence on the Windows endpoint

**Rules:** 100130 (Run key), 100131 (user Startup folder), 100132 (suspicious service) · **ATT&CK:** T1547.001, T1543.003 · **Status:** regexes tested; not yet tested live

## What it detects
Malware wants to survive a reboot. The three most common simple ways are:
| Method | Log | Rule |
|---|---|---|
| Registry Run key (`HKCU\...\CurrentVersion\Run`) | Sysmon 13 | 100130 |
| Shortcut or script in the user's Startup folder | Sysmon 11 | 100131 |
| New Windows service | System 7045 | 100132 |

## Gaps in the built-in rules that these fill
- **Run keys:** built-in 92300 matches every Run-key write but is **level 0**, which means it never shows as an alert. 100130 is its child and makes it visible at level 8.
- **Startup folder:** built-in rules watch `C:\ProgramData\...\StartUp` (all users) but not `C:\Users\<name>\AppData\Roaming\...\Startup`. Writing there needs no admin rights, so it's the one malware usually uses.
- **Services:** built-in 61138 reports every new service at level 5. 100132 raises it to 12 when the service binary is a script host (`cmd /c`, `powershell`, `mshta`…) or sits in a user-writable folder (`\Users\`, `\Temp\`, `\AppData\`, `\ProgramData\`).

## Likely false positives
- Software installers add Run keys and services all the time. Expect 100130 to be noisy on a real workstation. It would be tuned by excluding known installers (by signed image path).
- Some legitimate updaters install services from `ProgramData`.

## What it misses
- Scheduled tasks (T1053.005), WMI subscriptions and many other persistence methods. Those are on the roadmap.
