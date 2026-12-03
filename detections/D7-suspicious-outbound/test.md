# D7 test plan

## Pre-check
- [ ] Confirm Sysmon logs Event 3 for these processes (see `configs/sysmon/README.md`)

## PowerShell to a public site (100160)
```powershell
Invoke-WebRequest https://example.com -UseBasicParsing | Out-Null
```

## LOLBin to a public site (100161)
```cmd
certutil -urlcache -split -f https://example.com/ %TEMP%\d7test.txt
del %TEMP%\d7test.txt
```
Defender may block or flag `certutil -urlcache`. Record what happens either way.

## Unusual port (100162)
On kali-attacker: `nc -lvnp 4444`
On win-endpoint:
```powershell
Test-NetConnection 10.10.10.50 -Port 4444
```

## Evidence to save
- [ ] Sysmon Event 3 entries for each test
- [ ] Wazuh alerts → `screenshots/D7-*.png`
- [ ] Note any test where Sysmon did NOT log the connection, and the config change that fixed it
