# D3: Suspicious PowerShell

**Rules:** 100120 (encoded command), 100121 (download), 100122 (download + execute) · **ATT&CK:** T1059.001, T1027, T1105 · **Status:** regexes tested; not yet tested live

## What it detects
| Rule | Pattern | Why attackers do it |
|---|---|---|
| 100120 | `powershell -enc <base64>` started by **any** parent process | Hides the real command from someone glancing at a process list or log |
| 100121 | Script block that downloads (`Net.WebClient`, `Invoke-WebRequest`, `iwr`, `irm`, `Start-BitsTransfer`) | Pulling a second-stage tool onto the machine |
| 100122 | Download **and** `IEX`/`Invoke-Expression` in the same script block | A "download cradle": the code runs straight from memory and never touches disk |

## Two log sources, on purpose
- **Sysmon Event 1** (process creation) shows the *command line*: `-enc SQBFAFgA...`, still encoded.
- **PowerShell Event 4104** (script block logging) shows the *decoded script text*, after PowerShell has de-obfuscated it.

Encoding hides the command from Event 1 but not from 4104, which is why both are collected.

## Gaps in the built-in rules that these fill
- Wazuh catches `-enc` only when the **parent** is PowerShell or WMI (0800-sysmon_id_1.xml). If a user or a malicious document launches it from `cmd.exe` or `explorer.exe`, nothing fires. 100120 covers any parent.
- Built-in 91837 flags `IEX` at level 4 but doesn't look for a download. 100122 is its child, and it raises the level to 12 when both appear.

## Regex details
- PowerShell accepts any unambiguous prefix of `-EncodedCommand` (`-e`, `-en`, `-enc` …) and also `/` instead of `-`, so the rule lists them all.
- 100120 requires 16+ base64 characters after the switch. Without that, `-ep bypass` or `-ExecutionPolicy` could slip in. The tests in `tests/test_rule_regexes.py` cover both cases.
- `\birm\b` uses word boundaries so that `Get-Firmware` doesn't match `irm`.

## Likely false positives
- Management tools (SCCM, Intune, some installers) legitimately use `-EncodedCommand`. These would be tuned out by parent process or by a hash of the command.
- Admin scripts that use `Invoke-WebRequest` will trigger 100121. That's why it's only level 6.

## What it misses
- PowerShell run without `powershell.exe` (for example through `System.Management.Automation.dll` loaded by another program)
- Script block logging turned off by an attacker with admin rights, or PowerShell v2 (no 4104 logging), if it's still installed
