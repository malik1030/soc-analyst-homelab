# Sysmon configuration

**Choice: [SwiftOnSecurity sysmon-config](https://github.com/SwiftOnSecurity/sysmon-config)**, used unchanged at first.

Why this one:
- It's a single, heavily commented XML file, so I can read it and understand what each section logs.
- It's widely used as a starting point, and Wazuh's own Sysmon examples work with it.
- It already filters out a lot of normal Windows noise, which matters on a 4 GB VM.

The alternative, [sysmon-modular](https://github.com/olafhartong/sysmon-modular), has wider ATT&CK coverage. It's built from many small modules, which is better for tuning later but harder to learn from at the start.

## Install (on win-endpoint, PowerShell as admin)

```powershell
# Download Sysmon from Microsoft Sysinternals and the config from the link above, then:
.\Sysmon64.exe -accepteula -i sysmonconfig-export.xml

# Check it's running and logging
Get-Service Sysmon64
Get-WinEvent -LogName Microsoft-Windows-Sysmon/Operational -MaxEvents 5
```

## Things to check during testing

- **Event 3 (network) is filtered.** The config only logs network connections for certain processes and ports. During D7 testing I need to confirm that PowerShell's outbound connection actually appears in the Sysmon log. If it doesn't, the rule can't fire, and the fix is in the Sysmon config, not the Wazuh rule.
- Any change I make to the config gets committed here, with the reason.
